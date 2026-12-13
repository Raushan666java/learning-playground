extends Node
## Headless test suite. Run it with:
##
##   godot --headless --path . res://tests/test_runner.tscn
##
## It boots the real project (autoloads included), exercises the pure gameplay
## math, drives a live player/obstacle, instantiates every scene, simulates the
## touch pads, then checks save corruption handling. Exit code 0 = all passed.

const TEST_SAVE := "user://dodge_test_save.json"
const TEST_SAVE_CORRUPT := "user://dodge_test_save.json.corrupt"

var _passed := 0
var _failed := 0
var _current := ""
var _group_checks := 0
var _group_failures := 0
var _original_save_path := ""


func _ready() -> void:
	_original_save_path = Save.save_path
	_cleanup_test_files()
	Save.save_path = TEST_SAVE
	Save.reload()
	Settings.reload()

	print("")
	print("=== Dodge the Blocks - automated tests ===")

	await get_tree().process_frame

	_test_config()
	_test_sanitize()
	_test_spawn_fairness()
	await _test_player()
	await _test_obstacle()
	_test_score()
	_test_audio_assets()
	await _test_screens()
	await _test_save_roundtrip()

	print("")
	print("RESULT: %d checks passed, %d failed." % [_passed, _failed])

	_cleanup_test_files()
	Save.save_path = _original_save_path
	Save.reload()
	Settings.reload()
	Audio.stop_all()
	await get_tree().process_frame
	await get_tree().process_frame
	await get_tree().process_frame

	get_tree().quit(1 if _failed > 0 else 0)


# ---------------------------------------------------------------- harness

func _begin(name: String) -> void:
	_current = name
	_group_checks = 0
	_group_failures = 0


func _finish(name: String) -> void:
	if _group_failures == 0:
		print("PASS  %-26s %3d checks" % [name, _group_checks])
	else:
		print("FAIL  %-26s %3d of %d checks failed" % [name, _group_failures, _group_checks])


func _check(condition: bool, message: String) -> void:
	_group_checks += 1
	_passed += 1
	if condition:
		return
	_passed -= 1
	_failed += 1
	_group_failures += 1
	push_error("FAIL [%s] %s" % [_current, message])


func _near(a: float, b: float, epsilon := 0.001) -> bool:
	return absf(a - b) <= epsilon


# ---------------------------------------------------------------- config

func _test_config() -> void:
	_begin("difficulty curve")

	_check(_near(GameConfig.speed_at(GameConfig.Mode.CLASSIC, 0.0), 300.0),
		"classic starts at 300 px/s")
	_check(GameConfig.speed_at(GameConfig.Mode.CLASSIC, 20.0) >
		GameConfig.speed_at(GameConfig.Mode.CLASSIC, 0.0), "speed rises with time")
	_check(_near(GameConfig.speed_at(GameConfig.Mode.CLASSIC, 9999.0), 760.0),
		"speed respects max_speed")
	_check(GameConfig.speed_at(GameConfig.Mode.PRACTICE, 0.0) <
		GameConfig.speed_at(GameConfig.Mode.CLASSIC, 0.0), "practice is slower")

	_check(_near(GameConfig.spawn_interval_at(GameConfig.Mode.CLASSIC, 0.0), 1.05),
		"classic spawn interval at t=0")
	_check(GameConfig.spawn_interval_at(GameConfig.Mode.CLASSIC, 20.0) <
		GameConfig.spawn_interval_at(GameConfig.Mode.CLASSIC, 0.0), "spawns get faster")
	_check(_near(GameConfig.spawn_interval_at(GameConfig.Mode.CLASSIC, 9999.0), 0.40),
		"spawn interval respects min_interval")

	_check(GameConfig.score_for_time(-4.0) == 0, "negative time scores zero")
	_check(GameConfig.score_for_time(0.0) == 0, "zero time scores zero")
	_check(GameConfig.score_for_time(1.09) == 10, "1.09 s scores 10")
	_check(GameConfig.score_for_time(12.34) == 123, "12.34 s scores 123")

	_check(_near(GameConfig.goal_time(GameConfig.Mode.CHALLENGE), 60.0),
		"challenge goal is 60 s")
	_check(_near(GameConfig.goal_time(GameConfig.Mode.CLASSIC), 0.0),
		"classic has no goal")
	_check(GameConfig.mode_key(GameConfig.Mode.PRACTICE) == "practice", "mode key mapping")
	_check(GameConfig.mode_label(GameConfig.Mode.CHALLENGE) == "Challenge", "mode label mapping")

	_finish("difficulty curve")


# ---------------------------------------------------------------- save sanitising

func _test_sanitize() -> void:
	_begin("save sanitising")
	var save_script: GDScript = load("res://scripts/save_manager.gd")

	var clean: Dictionary = save_script.sanitize({})
	_check(int(clean["best"]["classic"]) == 0, "missing best defaults to 0")
	_check(_near(float(clean["settings"]["music"]), 0.7), "missing music defaults to 0.7")
	_check(bool(clean["settings"]["vibrate"]), "missing vibrate defaults on")
	_check(int(clean["stats"]["runs"]) == 0, "missing runs defaults to 0")

	var dirty := {
		"best": {"classic": "42", "challenge": -5, "practice": 7.9},
		"settings": {"music": 4.2, "sfx": -3.0, "vibrate": "false", "touch_controls": 0},
		"stats": {"runs": "3", "total_time": "12.5"},
	}
	var fixed: Dictionary = save_script.sanitize(dirty)
	_check(int(fixed["best"]["classic"]) == 42, "numeric string best is parsed")
	_check(int(fixed["best"]["challenge"]) == 0, "negative best is clamped to 0")
	_check(int(fixed["best"]["practice"]) == 7, "float best is truncated")
	_check(_near(float(fixed["settings"]["music"]), 1.0), "music is clamped to 1.0")
	_check(_near(float(fixed["settings"]["sfx"]), 0.0), "sfx is clamped to 0.0")
	_check(not bool(fixed["settings"]["vibrate"]), "string false becomes false")
	_check(not bool(fixed["settings"]["touch_controls"]), "0 becomes false")
	_check(int(fixed["stats"]["runs"]) == 3, "runs parsed from string")
	_check(_near(float(fixed["stats"]["total_time"]), 12.5), "total_time parsed from string")

	var garbage: Dictionary = save_script.sanitize({
		"best": "not a dictionary",
		"settings": [1, 2, 3],
		"stats": 17,
	})
	_check(int(garbage["best"]["classic"]) == 0, "wrong best type falls back")
	_check(_near(float(garbage["settings"]["sfx"]), 0.8), "wrong settings type falls back")
	_check(int(garbage["stats"]["runs"]) == 0, "wrong stats type falls back")

	var half: Dictionary = save_script.sanitize({"best": {"classic": null}})
	_check(int(half["best"]["classic"]) == 0, "null best falls back to 0")

	_finish("save sanitising")


# ---------------------------------------------------------------- spawning

func _test_spawn_fairness() -> void:
	_begin("spawn fairness")
	var rng := RandomNumberGenerator.new()
	rng.seed = 991177

	var min_x := 36.0 + 70.0 * 0.5
	var max_x := 720.0 - 36.0 - 70.0 * 0.5
	var checked_waves := 0

	for i in 400:
		var avoid_x := rng.randf_range(0.0, 720.0)
		var positions := ObstacleSpawner.pick_x_positions(
			2, 720.0, 36.0, 70.0, avoid_x, ObstacleSpawner.MIN_PLAYER_GAP,
			ObstacleSpawner.MIN_WAVE_GAP, rng)
		_check(positions.size() >= 1 and positions.size() <= 2, "wave size stays in range")
		checked_waves += 1
		for x in positions:
			_check(x >= min_x - 0.01 and x <= max_x + 0.01, "spawn stays inside margins")
			_check(absf(x - avoid_x) >= ObstacleSpawner.MIN_PLAYER_GAP - 0.01,
				"spawn keeps away from the player")
		if positions.size() == 2:
			_check(absf(positions[0] - positions[1]) >= ObstacleSpawner.MIN_WAVE_GAP - 0.01,
				"same-wave gap is passable")
	_finish("spawn fairness (%d waves)" % checked_waves)

	_begin("narrow screen fallback")
	var narrow := ObstacleSpawner.pick_x_positions(
		2, 120.0, 36.0, 70.0, 60.0, 92.0, 190.0, rng)
	_check(narrow.size() == 1, "narrow field returns a single safe spawn")
	_check(_near(narrow[0], 60.0), "narrow field falls back to centre")
	_finish("narrow screen fallback")


# ---------------------------------------------------------------- player

func _test_player() -> void:
	_begin("player movement")
	var player_scene: PackedScene = load("res://scenes/player.tscn")
	var player := player_scene.instantiate() as Player
	add_child(player)
	await get_tree().process_frame
	player.set_physics_process(false)
	player.set_bounds(Rect2(0.0, 0.0, 720.0, 1280.0))
	player.position = Vector2(360.0, 1000.0)

	player.position.x = -500.0
	player.clamp_to_bounds()
	_check(_near(player.position.x, 26.0), "left edge clamps at half width")

	player.position.x = 5000.0
	player.clamp_to_bounds()
	_check(_near(player.position.x, 694.0), "right edge clamps at width minus half width")

	player.position.x = 360.0
	player.set_touch_direction(1.0)
	for i in 20:
		player._physics_process(1.0 / 60.0)
	_check(player.position.x > 360.0, "holding right moves right")

	player.set_touch_direction(-1.0)
	for i in 40:
		player._physics_process(1.0 / 60.0)
	_check(player.position.x < 420.0, "holding left moves left")

	player.position.x = 660.0
	player.set_touch_direction(1.0)
	for i in 180:
		player._physics_process(1.0 / 60.0)
	_check(player.position.x <= 694.001, "movement never leaves the right edge")
	_check(player.position.x >= 693.0, "movement reaches the right edge")

	player.set_touch_direction(0.0)
	player.set_bounds(Rect2(0.0, 0.0, 40.0, 1280.0))
	_check(_near(player.position.x, 20.0), "bounds narrower than the player centre it")

	player.set_bounds(Rect2(0.0, 0.0, 720.0, 1280.0))
	player.position = Vector2(360.0, 1000.0)
	player.set_shield_cooldown(11.0)
	_check(player.try_activate_shield(), "shield activates when ready")
	_check(player.is_shield_active(), "shield reports active")
	_check(not player.try_activate_shield(), "shield cannot stack while active")
	_check(player.cooldown_left() > 10.0, "cooldown starts at the configured value")

	for i in 170:
		player._physics_process(1.0 / 60.0)
	_check(not player.is_shield_active(), "shield expires on its own")
	_check(player.cooldown_left() > 0.0, "cooldown continues after the shield ends")
	_check(not player.try_activate_shield(), "shield cannot be used during cooldown")

	player.queue_free()
	await get_tree().process_frame
	_finish("player movement")


func _test_obstacle() -> void:
	_begin("obstacle + collision")
	var player_scene: PackedScene = load("res://scenes/player.tscn")
	var obstacle_scene: PackedScene = load("res://scenes/obstacle.tscn")

	# --- direct hit ends the player
	var player := player_scene.instantiate() as Player
	add_child(player)
	await get_tree().process_frame
	player.set_physics_process(false)
	player.set_bounds(Rect2(0.0, 0.0, 720.0, 1280.0))
	player.position = Vector2(360.0, 1000.0)

	var obstacle := obstacle_scene.instantiate() as Obstacle
	add_child(obstacle)
	obstacle.activate(Vector2(360.0, 1000.0), {
		"shape": Obstacle.Shape.BLOCK,
		"size": Vector2(68.0, 68.0),
		"speed": 0.0,
		"despawn_y": 2000.0,
	})
	for i in 4:
		await get_tree().physics_frame
	_check(not player.is_alive(), "touching an obstacle kills the player")

	obstacle.queue_free()
	player.queue_free()
	await get_tree().process_frame

	# --- shield blocks instead of killing
	var shielded := player_scene.instantiate() as Player
	add_child(shielded)
	await get_tree().process_frame
	shielded.set_physics_process(false)
	shielded.set_bounds(Rect2(0.0, 0.0, 720.0, 1280.0))
	shielded.position = Vector2(360.0, 1000.0)
	shielded.set_shield_cooldown(2.0)
	_check(shielded.try_activate_shield(), "shield ready for block test")

	var shield_obstacle := obstacle_scene.instantiate() as Obstacle
	add_child(shield_obstacle)
	shield_obstacle.activate(Vector2(360.0, 1000.0), {
		"shape": Obstacle.Shape.BLOCK,
		"size": Vector2(68.0, 68.0),
		"speed": 0.0,
		"despawn_y": 2000.0,
	})
	for i in 4:
		await get_tree().physics_frame
	_check(shielded.is_alive(), "shield prevents the hit")
	_check(not shield_obstacle.active, "shielded obstacle shatters")

	shield_obstacle.queue_free()
	shielded.queue_free()
	await get_tree().process_frame

	# --- despawn and near miss on one pooled obstacle
	var runner := player_scene.instantiate() as Player
	add_child(runner)
	await get_tree().process_frame
	runner.set_physics_process(false)
	runner.position = Vector2(360.0, 1000.0)

	var pooled := obstacle_scene.instantiate() as Obstacle
	add_child(pooled)
	await get_tree().process_frame
	var escaped_hits: Array[Obstacle] = []
	pooled.escaped.connect(func(o: Obstacle) -> void: escaped_hits.append(o))

	pooled.activate(Vector2(200.0, 100.0), {
		"shape": Obstacle.Shape.BLOCK, "size": Vector2(68.0, 68.0),
		"speed": 1000.0, "despawn_y": 400.0,
	})
	pooled.set_physics_process(false)
	pooled._physics_process(1.0)
	_check(escaped_hits.size() == 1, "off-screen obstacle reports escaped")
	_check(not pooled.active, "escaped obstacle returns to the pool")
	_check(pooled.position == Vector2(-1000.0, -1000.0), "parked obstacle is off screen")

	var misses: Array[int] = []
	pooled.near_miss.connect(func(points: int) -> void: misses.append(points))
	pooled.activate(Vector2(runner.position.x + 30.0, 880.0), {
		"shape": Obstacle.Shape.BLOCK, "size": Vector2(68.0, 68.0),
		"speed": 1000.0, "despawn_y": 2000.0,
	})
	pooled.set_physics_process(false)
	pooled._physics_process(0.2)
	_check(misses.size() == 1, "close pass awards one near miss")
	_check(misses.size() == 1 and misses[0] == GameConfig.NEAR_MISS_BONUS,
		"near miss uses the configured bonus")

	pooled.queue_free()
	runner.queue_free()
	await get_tree().process_frame
	_finish("obstacle + collision")


# ---------------------------------------------------------------- score

func _test_score() -> void:
	_begin("scoring")
	var manager := ScoreManager.new()
	var milestones: Array[int] = []
	manager.milestone.connect(func(value: int) -> void: milestones.append(value))

	manager.reset()
	manager.start()
	_check(manager.score == 0, "new run starts at zero")

	manager.elapsed = 10.0
	manager.recompute()
	_check(manager.score == 100, "10 seconds scores 100")

	manager.add_bonus(GameConfig.NEAR_MISS_BONUS)
	_check(manager.score == 115, "near-miss bonus is added")

	manager.elapsed = 24.0
	manager.recompute()
	_check(manager.score == 255, "bonus is preserved when time advances")
	_check(milestones == [250], "250 milestone fires exactly once")

	manager.elapsed = 60.0
	manager.recompute()
	_check(manager.score == 615, "60 seconds plus bonus scores 615")
	_check(milestones == [250, 500], "later milestones fire too")

	manager.stop()
	manager.elapsed = 70.0
	manager.recompute()
	_check(manager.score == 715, "manual recompute still works after stop")
	manager.free()
	_finish("scoring")


# ---------------------------------------------------------------- screens

func _test_audio_assets() -> void:
	_begin("audio assets")
	_check(ResourceLoader.exists(Audio.MUSIC_PATH), "music file exists")
	for key: String in Audio.SFX_PATHS.keys():
		var path: String = Audio.SFX_PATHS[key]
		_check(ResourceLoader.exists(path), "sfx exists: %s" % key)
		var stream := load(path)
		_check(stream is AudioStream, "sfx loads: %s" % key)

	# Music must loop; a one-shot SFX must not, or a pooled voice would repeat
	# the same sound forever.
	var music := Audio._load_stream(Audio.MUSIC_PATH, true) as AudioStreamWAV
	_check(music != null, "music stream loads")
	_check(music != null and music.loop_mode == AudioStreamWAV.LOOP_FORWARD,
		"music loops")
	var click := Audio._load_stream(Audio.SFX_PATHS["click"], false) as AudioStreamWAV
	_check(click != null, "click stream loads")
	_check(click != null and click.loop_mode == AudioStreamWAV.LOOP_DISABLED,
		"one-shot sfx does not loop")
	_finish("audio assets")


func _test_screens() -> void:
	_begin("main menu scene")
	var menu := (load("res://scenes/main_menu.tscn") as PackedScene).instantiate()
	add_child(menu)
	await get_tree().process_frame
	_check(menu.has_node("Content/PlayButton"), "play button exists")
	_check(menu.has_node("HowToOverlay/Panel/VBox/CloseButton"), "how-to close button exists")
	_check(menu.has_node("FadeLayer/Fade"), "menu has a fade layer")
	_check(menu.get_node("FadeLayer/Fade") is ScreenFade, "fade layer uses ScreenFade")
	menu.queue_free()
	await get_tree().process_frame
	_finish("main menu scene")

	GameState.set_mode(GameConfig.Mode.CLASSIC)
	_begin("game scene")
	var game := (load("res://scenes/game.tscn") as PackedScene).instantiate()
	add_child(game)
	await get_tree().process_frame
	await get_tree().physics_frame

	var spawner := game.get_node("Spawner") as ObstacleSpawner
	var player := game.get_node("Player") as Player
	var score := game.get_node("Score") as ScoreManager
	var hud := game.get_node("HUD/HUDControl") as Hud
	var pause_menu := game.get_node("PauseMenu") as PauseMenu
	var touch := game.get_node("TouchLayer/TouchControls") as TouchControls

	_check(player != null, "game has a player")
	_check(spawner != null, "game has a spawner")
	_check(score != null, "game has a score manager")
	_check(hud != null, "game has a HUD")
	_check(pause_menu != null, "game has a pause menu")
	_check(touch != null, "game has touch controls")
	_check(not hud.get_node("ChallengeBox").visible, "classic hides the challenge bar")

	spawner.stop()
	spawner.reset()
	var before := spawner.active_count()
	spawner.spawn_wave()
	await get_tree().physics_frame
	_check(spawner.active_count() == before + 1, "spawn_wave activates one obstacle")
	_check(spawner.spawn_count() == 1, "spawn counter increments")

	score.add_bonus(15)
	await get_tree().process_frame
	_check(hud.get_node("ScoreBox/ScoreLabel").text == str(score.score),
		"HUD mirrors the score")

	# --- touch pads, including two fingers at once
	_begin("touch controls")
	var directions: Array[float] = []
	var shield_taps: Array[int] = []
	touch.direction_changed.connect(func(direction: float) -> void: directions.append(direction))
	touch.shield_requested.connect(func() -> void: shield_taps.append(1))

	var left_point: Vector2 = touch.button_rect("left").get_center()
	var right_point: Vector2 = touch.button_rect("right").get_center()
	var shield_point: Vector2 = touch.button_rect("shield").get_center()
	_check(touch.button_rect("left").size.x > 0.0, "left pad has a rect")
	_check(touch.button_rect("left").position.x >= 0.0, "left pad starts on screen")
	_check(touch.button_rect("right").end.x <= game.get_viewport_rect().size.x + 0.01,
		"right pad ends on screen")
	_check(touch.button_rect("shield").get_center().x > left_point.x,
		"shield sits between the pads")

	touch._touch_at(0, left_point, true, false)
	_check(directions.size() == 1 and _near(directions[0], -1.0), "left touch steers left")
	touch._touch_at(1, right_point, true, false)
	_check(directions.size() == 2 and _near(directions[1], 0.0),
		"left + right cancel out")
	touch._touch_at(0, left_point, false, false)
	_check(directions.size() == 3 and _near(directions[2], 1.0),
		"releasing left while right is held steers right")
	touch._touch_at(1, right_point, false, false)
	_check(directions.size() == 4 and _near(directions[3], 0.0), "releasing both stops")

	touch._touch_at(2, shield_point, true, false)
	_check(shield_taps.size() == 1, "shield pad emits a request")
	touch._touch_at(2, shield_point, false, false)
	touch._touch_at(3, Vector2(4.0, 4.0), true, false)
	_check(shield_taps.size() == 1, "touches outside the pads are ignored")
	_finish("touch controls")

	# --- pause / resume
	_begin("pause + resume")
	game._pause()
	_check(get_tree().paused, "pause stops the scene tree")
	_check(pause_menu.is_open(), "pause menu opens")
	_check(not touch.visible, "touch pads hide while paused")
	game._resume()
	_check(not get_tree().paused, "resume unpauses the tree")
	_check(not pause_menu.is_open(), "pause menu closes")
	_check(touch.visible, "touch pads return after resume")
	_finish("pause + resume")

	# --- loss flow and result screen
	_begin("game over flow")
	spawner.stop()
	spawner.reset()
	game._end_run(false)
	await get_tree().create_timer(1.1).timeout
	var over := game.get_node("GameOver") as GameOverScreen
	_check(over.get_node("Root").visible, "game over screen appears")
	_check(GameState.last_score == score.score, "result stores the final score")
	_check(GameState.last_score >= 0, "final score is never negative")
	_check(not over.get_node("Root/Panel/VBox/ReviveButton").visible,
		"revive stays hidden while ads are disabled")
	_finish("game over flow")

	game.queue_free()
	await get_tree().process_frame
	await get_tree().process_frame

	# --- repeated scene load with challenge mode
	_begin("challenge mode scene")
	GameState.set_mode(GameConfig.Mode.CHALLENGE)
	var challenge := (load("res://scenes/game.tscn") as PackedScene).instantiate()
	add_child(challenge)
	await get_tree().process_frame
	var challenge_hud := challenge.get_node("HUD/HUDControl") as Hud
	_check(challenge_hud.get_node("ChallengeBox").visible, "challenge shows the objective bar")
	_check(challenge.get_node("Player") is Player, "second scene instance boots cleanly")
	challenge.queue_free()
	await get_tree().process_frame
	GameState.set_mode(GameConfig.Mode.CLASSIC)
	_finish("challenge mode scene")

	# --- settings screen
	_begin("settings screen")
	var settings := (load("res://scenes/settings.tscn") as PackedScene).instantiate()
	add_child(settings)
	await get_tree().process_frame
	var music_slider := settings.get_node("Margin/Content/MusicRow/MusicSlider") as HSlider
	_check(music_slider != null, "music slider exists")
	_check(_near(music_slider.value, Settings.music * 100.0, 0.6),
		"music slider reflects saved volume")
	settings.queue_free()
	await get_tree().process_frame
	_finish("settings screen")

	# --- result screen win state, standalone
	_begin("challenge result")
	var result := (load("res://scenes/game_over.tscn") as PackedScene).instantiate() as GameOverScreen
	add_child(result)
	await get_tree().process_frame
	result.show_result(1234, 900, true, true, 60.0, "Challenge", 60.0)
	await get_tree().process_frame
	_check(result.get_node("Root").visible, "result panel opens")
	_check(result.get_node("Root/Panel/VBox/Title").text == "CHALLENGE COMPLETE",
		"win shows the challenge title")
	_check(result.get_node("Root/Panel/VBox/NewBestLabel").visible, "new record badge appears")
	_check(result.get_node("Root/Panel/VBox/ObjectiveLabel").visible,
		"challenge objective line appears")
	_check(result.get_node("Root/Panel/VBox/ScoreLabel").text == "1234", "final score is shown")
	result.queue_free()
	await get_tree().process_frame
	_finish("challenge result")


# ---------------------------------------------------------------- persistence

func _test_save_roundtrip() -> void:
	_begin("save persistence")
	_cleanup_test_files()

	# Deliberately invalid JSON. Godot's parser prints a syntax error to the
	# console here; the test checks that the game recovers from it, so that
	# ERROR line is expected output rather than a failure.
	var file := FileAccess.open(TEST_SAVE, FileAccess.WRITE)
	_check(file != null, "test save file can be written")
	if file != null:
		file.store_string("{ this is not json")
		file.close()

	Save.reload()
	_check(Save.last_load_note.begins_with("corrupt"), "corrupt save is detected")
	_check(Save.get_best("classic") == 0, "corrupt save falls back to zero best")
	_check(FileAccess.file_exists(TEST_SAVE_CORRUPT), "corrupt save is quarantined")

	_check(Save.submit_run("classic", 321, 12.5), "first run sets a new best")
	_check(Save.get_best("classic") == 321, "best is readable immediately")
	_check(not Save.submit_run("classic", 300, 4.0), "lower score is not a new best")
	_check(Save.get_best("classic") == 321, "lower score keeps the old best")
	Save.submit_run("classic", -50, -2.0)
	_check(Save.get_best("classic") == 321, "negative score cannot lower the best")
	_check(int(Save.data["stats"]["runs"]) == 3, "runs statistic increments")
	_check(float(Save.data["stats"]["total_time"]) >= 16.5, "play time accumulates safely")

	Save.reset_in_memory()
	Save.reload()
	_check(Save.get_best("classic") == 321, "best survives a reload")
	_check(int(Save.data["stats"]["runs"]) == 3, "stats survive a reload")

	Save.set_setting("music", 0.42)
	Save.set_setting("sfx", 0.13)
	Save.reload()
	Settings.reload()
	_check(_near(Settings.music, 0.42), "music setting survives a reload")
	_check(_near(Settings.sfx, 0.13), "sfx setting survives a reload")
	_check(Save.get_best("challenge") == 0, "other modes keep their own best")
	_finish("save persistence")


func _cleanup_test_files() -> void:
	for path in [TEST_SAVE, TEST_SAVE_CORRUPT]:
		if FileAccess.file_exists(path):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(path))
