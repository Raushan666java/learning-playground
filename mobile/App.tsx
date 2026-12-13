import { useState } from 'react';
import { Platform, Pressable, ScrollView, StyleSheet as S, Text, TextInput, View } from 'react-native';
import { StatusBar } from 'expo-status-bar';
import { trace } from './drill';

type Lesson = {title:string; concept:string; rule:string; example:string; drills:number[][]};
const origin = process.env.EXPO_PUBLIC_API_URL ||
  (Platform.OS === 'android' ? 'http://10.0.2.2:8000' : 'http://localhost:8000');

function Action({label, run, disabled=false}: {label:string; run:()=>void; disabled?:boolean}) {
  return <Pressable accessibilityRole="button" disabled={disabled} onPress={run}
    style={({pressed})=>[s.button,{opacity:disabled || pressed ? .55 : 1}]}>
    <Text style={s.buttonText}>{label}</Text>
  </Pressable>;
}

export default function App() {
  const [token,setToken] = useState('');
  const [lesson,setLesson] = useState<Lesson>();
  const [busy,setBusy] = useState(false);
  const [error,setError] = useState('');

  async function load() {
    setBusy(true);
    setError('');
    const controller = new AbortController();
    const timer = setTimeout(()=>controller.abort(),12000);
    try {
      const url = new URL(origin);
      if (url.protocol !== 'https:' && !(__DEV__ && ['localhost','127.0.0.1','10.0.2.2'].includes(url.hostname))) {
        setError('Use an HTTPS address for the lesson server.');
        return;
      }
      const response = await fetch(url.origin+'/api/v1/lessons/kadane',{
        headers:{Authorization:'Bearer '+token.trim()}, signal:controller.signal
      });
      if (response.status === 401) {
        setError('Access denied. Check your pilot token.');
        return;
      }
      if (!response.ok) throw Error();
      const data:Lesson = await response.json();
      if (![data.title,data.rule,data.concept,data.example].every(x=>typeof x==='string') ||
          !Array.isArray(data.drills) || !data.drills.length ||
          !data.drills.every(d=>Array.isArray(d) && d.length && d.every(Number.isSafeInteger))) throw Error();
      setLesson(data);
      setToken('');
    } catch {
      setError('Could not load the lesson. Check your connection and try again.');
    } finally { clearTimeout(timer); setBusy(false); }
  }

  return <ScrollView style={s.page} contentContainerStyle={s.content} keyboardShouldPersistTaps="handled">
    <StatusBar style="dark"/>
    <Text style={s.tag}>STUDY LOOP    /    PYTHON</Text>
    {lesson ? <Practice lesson={lesson} close={()=>setLesson(undefined)}/> : <>
      <Text style={s.title}>Ready for a quick drill?</Text>
      <Text style={s.body}>Pick up Kadane’s algorithm with three short exercises. Enter your personal pilot token to start.</Text>
      <TextInput style={s.input} secureTextEntry autoCapitalize="none" autoCorrect={false}
        accessibilityLabel="Pilot token" placeholder="Pilot token" value={token} onChangeText={setToken}/>
      {!!error && <Text accessibilityRole="alert" style={s.body}>{error}</Text>}
      <Action label={busy?'Loading…':'Open lesson →'} disabled={busy || !token.trim()} run={load}/>
    </>}
  </ScrollView>;
}

function Practice({lesson,close}:{lesson:Lesson;close:()=>void}) {
  const [index,setIndex] = useState(0);
  const [answer,setAnswer] = useState('');
  const [checked,setChecked] = useState(false);
  if (index===lesson.drills.length) return <>
    <Text style={s.title}>Practice complete</Text>
    <Text style={s.body}>You found all three sums. Can you explain why starting the best sum at zero fails for all-negative inputs?</Text>
    <Action label="Try again" run={()=>setIndex(0)}/>
    <Action label="Close lesson" run={close}/>
  </>;
  const numbers=lesson.drills[index];
  const {best,steps}=trace(numbers);
  const correct=checked && Number(answer)===best;
  return <>
    <Text style={s.title}>{lesson.title}</Text>
    <Text style={s.body}>{lesson.concept}</Text>
    <View style={s.card}>
      <Text style={s.tag}>THE RULE</Text>
      <Text style={s.body}>{lesson.rule}</Text>
      <Text style={s.body}>{lesson.example}</Text>
    </View>
    <Text style={s.tag}>DRILL {index+1} OF {lesson.drills.length}</Text>
    <Text style={s.numbers}>[ {numbers.join(',  ')} ]</Text>
    <TextInput accessibilityLabel="Largest sum" style={s.input} placeholder="Largest sum" value={answer}
      editable={!correct} onChangeText={v=>{setAnswer(v);setChecked(false)}}/>
    {checked && <Text accessibilityLiveRegion="polite" style={s.body}>{correct?'Correct!':'Try again. Look for the largest carry.'} Carry: {steps.join(' → ')}</Text>}
    <Action label={correct?(index+1===lesson.drills.length?'Finish':'Next drill →'):'Check answer'}
      disabled={!/^-?\d+$/.test(answer.trim())} run={()=>{
        if (!correct) return setChecked(true);
        setIndex(index+1); setAnswer(''); setChecked(false);
      }}/>
  </>;
}

const s=S.create({
  page:{backgroundColor:'#f6f7f1'},
  content:{paddingHorizontal:24,paddingTop:72,paddingBottom:60,gap:18,maxWidth:600,width:'100%',alignSelf:'center'},
  tag:{color:'#176353',fontSize:13,fontWeight:'800',letterSpacing:1.6},
  title:{color:'#122f2b',fontSize:34,fontWeight:'800',letterSpacing:-1},
  body:{color:'#29453e',fontSize:17,lineHeight:25},
  numbers:{color:'#122f2b',fontSize:24,fontWeight:'700'},
  card:{backgroundColor:'#dff0e7',padding:20,borderRadius:18,gap:12},
  input:{backgroundColor:'white',borderRadius:14,borderColor:'#77978a',borderWidth:1,padding:16,fontSize:18,color:'#122f2b'},
  button:{backgroundColor:'#10594c',padding:18,borderRadius:14,alignItems:'center'},
  buttonText:{fontSize:17,color:'white',fontWeight:'700'}
});
