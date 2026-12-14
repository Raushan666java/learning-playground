<?php
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
function reply(int $code, array $data): never {
    http_response_code($code);
    echo json_encode($data, JSON_THROW_ON_ERROR);
    exit;
}
$action = $_GET['action'] ?? '';
$method = $_SERVER['REQUEST_METHOD'];
if ($action !== 'state' && ($method !== 'POST' || !str_starts_with($_SERVER['CONTENT_TYPE'] ?? '', 'application/json'))) {
    reply(405, ['error'=>'Use a JSON POST request.']);
}
session_name('journey_studio');
session_set_cookie_params(['httponly'=>true, 'secure'=>getenv('LMS_HTTPS') === '1', 'samesite'=>'Strict','path'=>rtrim(str_replace(chr(92), '/', dirname($_SERVER['SCRIPT_NAME'])), '/').'/']);
session_start();
if ($action === 'state' && empty($_SESSION['uid'])) reply(200, ['user'=>null,'progress'=>(object)[]]);
try {
    $dsn = getenv('LMS_DSN');
    if (!$dsn) reply(503, ['error'=>'Account sync requires a configured LMS database. Guest study is available.']);
    $db = new PDO($dsn, getenv('LMS_DB_USER') ?: null, getenv('LMS_DB_PASSWORD') ?: null, [PDO::ATTR_ERRMODE=>PDO::ERRMODE_EXCEPTION]);
    $mysql = $db->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql';
    $db->exec('CREATE TABLE IF NOT EXISTS studio_users (id VARCHAR(32) PRIMARY KEY, email VARCHAR(254) NOT NULL UNIQUE, password_hash VARCHAR(255) NOT NULL)');
    $db->exec('CREATE TABLE IF NOT EXISTS studio_progress (learner VARCHAR(32) NOT NULL, chapter VARCHAR(20) NOT NULL, record TEXT NOT NULL, PRIMARY KEY(learner,chapter), FOREIGN KEY(learner) REFERENCES studio_users(id))');
    $db->exec('CREATE TABLE IF NOT EXISTS studio_instructors (learner VARCHAR(32) PRIMARY KEY, FOREIGN KEY(learner) REFERENCES studio_users(id))');
    $db->exec('CREATE TABLE IF NOT EXISTS studio_submissions (id VARCHAR(32) PRIMARY KEY, learner VARCHAR(32) NOT NULL, chapter VARCHAR(20) NOT NULL, evidence TEXT NOT NULL, verdict VARCHAR(12), feedback TEXT, submitted_at BIGINT NOT NULL, FOREIGN KEY(learner) REFERENCES studio_users(id))');
    $db->exec('CREATE TABLE IF NOT EXISTS studio_paths (id VARCHAR(32) PRIMARY KEY, owner_id VARCHAR(32) NOT NULL, title VARCHAR(120) NOT NULL, chapters MEDIUMTEXT NOT NULL, published SMALLINT NOT NULL, created_at BIGINT NOT NULL, FOREIGN KEY(owner_id) REFERENCES studio_users(id))');
    $db->exec('CREATE TABLE IF NOT EXISTS studio_practice (learner VARCHAR(32) NOT NULL, topic VARCHAR(40) NOT NULL, record TEXT NOT NULL, PRIMARY KEY(learner,topic), FOREIGN KEY(learner) REFERENCES studio_users(id))');
    $input = json_decode(file_get_contents('php://input', false, null, 0, 40000), true) ?? [];
    if ($action === 'register' || $action === 'login') {
        $email = strtolower(trim((string)($input['email'] ?? '')));
        $password = $input['password'] ?? '';
        if (!filter_var($email,FILTER_VALIDATE_EMAIL) || strlen($email)>254 || !is_string($password) || strlen($password)>72) reply(400,['error'=>'Enter a valid email and password.']);
        if ($action === 'register') {
            if (strlen($password)<10) reply(400,['error'=>'Use at least 10 characters for your password.']);
            $id = bin2hex(random_bytes(16));
            try {
                $db->prepare('INSERT INTO studio_users (id,email,password_hash) VALUES (?,?,?)')->execute([$id,$email,password_hash($password,PASSWORD_DEFAULT)]);
            } catch (PDOException $e) {
                if ($e->getCode()==='23000') reply(409,['error'=>'This account already exists.']);
                throw $e;
            }
        } else {
            $q=$db->prepare('SELECT id,password_hash FROM studio_users WHERE email=?');
            $q->execute([$email]);
            $user=$q->fetch(PDO::FETCH_ASSOC);
            if (!$user || !password_verify($password,$user['password_hash'])) reply(401,['error'=>'Invalid email or password.']);
            $id=$user['id'];
        }
        session_regenerate_id(true);
        $_SESSION=['uid'=>$id,'email'=>$email];
        reply(200,['user'=>$email]);
    }
    if ($action==='logout') { $_SESSION=[]; session_destroy(); reply(200,['ok'=>true]); }
    $uid=$_SESSION['uid'] ?? null;
    if (!$uid) reply(401,['error'=>'Sign in to sync.']);
    $role=$db->prepare('SELECT learner FROM studio_instructors WHERE learner=?');
    $role->execute([$uid]); $instructor=(bool)$role->fetchColumn();
    if ($action==='state') {
        $q=$db->prepare('SELECT chapter,record FROM studio_progress WHERE learner=?');
        $q->execute([$uid]); $state=[];
        foreach ($q as $row) $state[$row['chapter']]=json_decode($row['record'],true);
        $q=$db->prepare('SELECT topic,record FROM studio_practice WHERE learner=?');
        $q->execute([$uid]); $practice=[];
        foreach ($q as $row) $practice[$row['topic']]=json_decode($row['record'],true);
        reply(200,['user'=>$_SESSION['email'],'practice'=>(object)$practice,'progress'=>(object)$state,'instructor'=>$instructor]);
    }
    if ($action==='practice') {
        $topic=$input['topic'] ?? null;
        $note=$input['note'] ?? null;
        $score=$input['checks'] ?? null;
        if (!is_string($topic) || !preg_match('/^[a-z][a-z0-9-]{0,39}$/D',$topic)
            || !is_string($note) || trim($note)==='' || strlen($note)>2400
            || !is_int($score) || $score<0 || $score>3)
            reply(400,['error'=>'Check the reflection and self-assessment.']);
        $db->beginTransaction();
        $q=$db->prepare('SELECT record FROM studio_practice WHERE learner=? AND topic=?'.($mysql?' FOR UPDATE':''));
        $q->execute([$uid,$topic]);
        $old=json_decode($q->fetchColumn() ?: '{}',true);
        $now=(int)(microtime(true)*1000);
        $stage=$score<3 ? 0 : min(4,($old['stage'] ?? -1)+((!$old || $old['due']<=$now)?1:0));
        $record=['attempts'=>($old['attempts'] ?? 0)+1,'stage'=>$stage,'due'=>$now+[1,3,7,14,30][$stage]*86400000,'note'=>$note,'checks'=>$score];
        $q=$db->prepare($old?'UPDATE studio_practice SET record=? WHERE learner=? AND topic=?':'INSERT INTO studio_practice(record,learner,topic) VALUES(?,?,?)');
        $q->execute([json_encode($record,JSON_THROW_ON_ERROR),$uid,$topic]);
        $db->commit();
        reply(200,['record'=>$record]);
    }
    if ($action==='paths') {
        $q=$db->prepare('SELECT id,title,chapters,published FROM studio_paths WHERE owner_id=? OR published=1 ORDER BY created_at DESC');
        $q->execute([$uid]); $paths=[];
        foreach($q->fetchAll(PDO::FETCH_ASSOC) as $path) {
            $path['chapters']=json_decode($path['chapters'],true);
            $paths[]=$path;
        }
        reply(200,['paths'=>$paths]);
    }
    if ($action==='createPath') {
        $title=trim((string)($input['title'] ?? ''));
        $chapters=$input['chapters'] ?? [];
        $public=($input['published'] ?? false)===true;
        if ($public && !$instructor) reply(403,['error'=>'Instructor access required to publish a shared path.']);
        if ($title==='' || strlen($title)>120 || !is_array($chapters) || !$chapters || count($chapters)>1600) reply(400,['error'=>'Enter a title and select chapters.']);
        foreach($chapters as $chapter) {
            if (!is_string($chapter) || !preg_match('/^[a-f0-9]{20}$/D',$chapter) || !is_file(__DIR__.'/data/chapters/'.$chapter.'.json')) reply(400,['error'=>'Unknown chapter.']);
        }
        $id=bin2hex(random_bytes(16));
        $db->prepare('INSERT INTO studio_paths (id,owner_id,title,chapters,published,created_at) VALUES (?,?,?,?,?,?)')->execute([$id,$uid,$title,json_encode(array_values(array_unique($chapters))),$public?1:0,(int)(microtime(true)*1000)]);
        reply(201,['id'=>$id]);
    }
    if ($action==='submissions') {
        $sql='SELECT id,chapter,evidence,verdict,feedback,submitted_at FROM studio_submissions';
        $q=$db->prepare($sql.($instructor?' WHERE verdict IS NULL':' WHERE learner=?').' ORDER BY submitted_at DESC LIMIT 150');
        $q->execute($instructor?[]:[$uid]);
        reply(200,['items'=>$q->fetchAll(PDO::FETCH_ASSOC)]);
    }
    if ($action==='submit') {
        $chapter=$input['chapter'] ?? '';
        $evidence=trim((string)($input['evidence'] ?? ''));
        if (!is_string($chapter) || !preg_match('/^[a-f0-9]{20}$/D',$chapter) || !is_file(__DIR__.'/data/chapters/'.$chapter.'.json') || strlen($evidence)<10 || strlen($evidence)>12000)
            reply(400,['error'=>'Select a chapter and enter 10 to 12,000 bytes of evidence.']);
        $id=bin2hex(random_bytes(16));
        $db->prepare('INSERT INTO studio_submissions (id,learner,chapter,evidence,submitted_at) VALUES (?,?,?,?,?)')->execute([$id,$uid,$chapter,$evidence,(int)(microtime(true)*1000)]);
        reply(201,['id'=>$id]);
    }
    if ($action==='review') {
        if (!$instructor) reply(403,['error'=>'Instructor access required.']);
        $feedback=trim((string)($input['feedback'] ?? ''));
        $verdict=$input['verdict'] ?? '';
        if (!in_array($verdict,['passed','revise'],true) || $feedback==='' || strlen($feedback)>12000) reply(400,['error'=>'Choose a verdict and enter feedback.']);
        $q=$db->prepare('UPDATE studio_submissions SET verdict=?,feedback=? WHERE id=? AND verdict IS NULL');
        $q->execute([$verdict,$feedback,$input['id'] ?? '']);
        if (!$q->rowCount()) reply(409,['error'=>'This submission is no longer pending.']);
        reply(200,['ok'=>true]);
    }
    if (!in_array($action,['save','quiz'],true)) reply(404,['error'=>'Unknown operation.']);
    $id=$input['id'] ?? ''; $patch=$input['patch'] ?? null;
    if (!is_string($id) || !preg_match('/^[a-f0-9]{20}$/D',$id) || !is_file(__DIR__.'/data/chapters/'.$id.'.json') || ($action==='save' && (!is_array($patch) || !$patch || array_key_exists('score',$patch)))) reply(400,['error'=>'Invalid chapter or progress.']);
    if ($action==='quiz') {
        $quiz=json_decode(file_get_contents(__DIR__.'/data/chapters/'.$id.'.json'),true)['quiz'];
        $answers=$input['answers'] ?? null;
        if (!$quiz || !is_array($answers) || count($answers)!==count($quiz)) reply(400,['error'=>'Answer every question.']);
        $correct=0;
        foreach ($quiz as $i=>$question) {
            $answer=$answers[$i] ?? null;
            if (!is_int($answer) || $answer<0 || $answer>=count($question['choices'])) reply(400,['error'=>'Choose a listed answer.']);
            if ($answer===$question['answer']) $correct++;
        }
        $patch=['score'=>(int)round(100*$correct/count($quiz))];
    }
    foreach ($patch as $k=>$v) {
        $valid=match($k) {
            'done','visited'=>is_bool($v), 'note'=>is_string($v) && strlen($v)<=32000,
            'stage'=>is_int($v) && $v>=0 && $v<=4, 'score'=>is_int($v) && $v>=0 && $v<=100,
            'due'=>is_int($v) && $v>=0, default=>false
        };
        if (!$valid) reply(400,['error'=>'Invalid progress field.']);
    }
    $db->beginTransaction();
    $insert=$mysql?'INSERT IGNORE':'INSERT OR IGNORE';
    $db->prepare($insert.' INTO studio_progress (learner,chapter,record) VALUES (?,?,?)')->execute([$uid,$id,'{}']);
    $q=$db->prepare('SELECT record FROM studio_progress WHERE learner=? AND chapter=?'.($mysql?' FOR UPDATE':''));
    $q->execute([$uid,$id]); $old=json_decode($q->fetchColumn(),true);
    if (isset($patch['score'])) $patch['score']=max($old['score'] ?? 0,$patch['score']);
    $record=array_merge($old,$patch,['updated'=>(int)(microtime(true)*1000)]);
    $db->prepare('UPDATE studio_progress SET record=? WHERE learner=? AND chapter=?')->execute([json_encode($record),$uid,$id]);
    $db->commit(); reply(200,['record'=>$record]);
} catch (Throwable $e) {
    if (isset($db) && $db->inTransaction()) $db->rollBack();
    reply(503,['error'=>'Account service unavailable. Please retry.']);
}
