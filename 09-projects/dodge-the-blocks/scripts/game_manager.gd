extends Node2D
## Run controller. Owns the flow (start -> play -> pause -> result -> restart),
## wires the systems together with signals, and is the only node that changes
## scene. Gameplay stays in the player/spawner/score nodes.

const MENU_SCENE := "res://scenes/main_menu.tscn"

@onready var background: Background = $Background
@onready var effects: Effects = $Effects
@onready var spawner: ObstacleSpawner = $Spawner
@onready var player: Player = $Player
@onready var score: ScoreManager = $Score
@onready var hud: Hud = $HUD/HUDControl
@onready var touch: TouchControls = $TouchLayer/TouchControls
@onready var pause_menu: PauseMenu = $PauseMenu
@onready var game_over: GameOverScreen = $GameOver
@onready var fade: ScreenFade = $FadeLayer/Fade

var _mode := 0
var _goal := 0.0
var _ended := false
var _paused := false
var _leaving := false
var _challenge_tick := 0.0


func _ready() -> void:
	_mode = GameState.mode
	_goal = GameConfig.goal_time(_mode)

	_wire()
	get_viewport().size_changed.connect(_on_viewport_resized)
	Audio.play_music()
	_start_run()


func _wire() -> void:
	hud.pause_pressed.connect(_on_pause_requested)
	touch.direction_changed.connect(player.set_touch_direction)
	touch.shield_requested.connect(_on_shield_requested)

	player.hit_taken.connect(_on_player_hit)
	player.shield_activated.connect(_on_shield_activated)
	player.shield_blocked.connect(_on_shield_blocked)
	player.shield_state_changed.connect(_on_shield_state)

	score.score_changed.connect(hud.set_score)
	score.milestone.connect(_on_milestone)

	spawner.spawned.connect(_on_obstacle_spawned)

	pause_menu.resume_pressed.connect(_resume)
	pause_menu.replay_pressed.connect(_restart)
	pause_menu.menu_pressed.connect(_go_menu)
	game_over.replay_pressed.connect(_restart)
	game_over.menu_pressed.connect(_go_menu)


# ---------------------------------------------------------------- start

func _start_run() -> void:
	_ended = false
	_paused = false
	_leaving = false
	_challenge_tick = 0.0

	var viewport_size := _viewport_size()
	_apply_geometry(viewport_size)

	hud.setup_mode(_mode)
	hud.set_best(Save.get_best(GameState.mode_key()))
	touch.set_enabled(true)
	touch.set_shield_ready(true)

	player.position = Vector2(viewport_size.x * 0.5, viewport_size.y - 280.0)
	player.set_shield_cooldown(GameConfig.shield_cooldown(_mode))
	player.clamp_to_bounds()

	score.reset()
	score.start()

	spawner.reset()
	spawner.configure(_mode, viewport_size.x, viewport_size.y + 140.0)
	spawner.start()


func _viewport_size() -> Vector2:
	var size := get_viewport_rect().size
	return Vector2(maxf(320.0, size.x), maxf(480.0, size.y))


func _apply_geometry(viewport_size: Vector2) -> void:
	player.set_bounds(Rect2(Vector2.ZERO, viewport_size))
	player.position.y = maxf(240.0, viewport_size.y - 280.0)


func _on_viewport_resized() -> void:
	if _leaving:
		return
	var viewport_size := _viewport_size()
	_apply_geometry(viewport_size)
	spawner.configure(_mode, viewport_size.x, viewport_size.y + 140.0)


# ---------------------------------------------------------------- loop

func _process(delta: float) -> void:
	if _ended or _paused or _leaving:
		return
	if _goal <= 0.0:
		return

	_challenge_tick += delta
	if _challenge_tick >= 0.1:
		_challenge_tick = 0.0
		hud.set_challenge_progress(score.elapsed, _goal)

	if score.elapsed >= _goal:
		_end_run(true)


func _unhandled_input(event: InputEvent) -> void:
	if _leaving or _ended:
		return
	if event.is_action_pressed("pause"):
		_on_pause_requested()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("ability"):
		_on_shield_requested()
		get_viewport().set_input_as_handled()


func _notification(what: int) -> void:
	match what:
		NOTIFICATION_WM_GO_BACK_REQUEST:
			if _leaving:
				return
			if _paused:
				_resume()
			elif _ended:
				_go_menu()
			else:
				_pause()
		NOTIFICATION_APPLICATION_PAUSED, NOTIFICATION_WM_WINDOW_FOCUS_OUT:
			if OS.has_feature("mobile") and not _ended and not _paused and not _leaving:
				_pause()


# ---------------------------------------------------------------- obstacles

func _on_obstacle_spawned(obstacle: Obstacle) -> void:
	if not obstacle.near_miss.is_connected(_on_near_miss):
		obstacle.near_miss.connect(_on_near_miss)
	if not obstacle.shattered.is_connected(_on_shattered):
		obstacle.shattered.connect(_on_shattered)


func _on_near_miss(points: int) -> void:
	if _ended or _paused:
		return
	score.add_bonus(points)
	hud.show_bonus(points)
	Audio.play_sfx("point")


func _on_shattered(_obstacle: Obstacle, at: Vector2, color: Color) -> void:
	effects.burst(at, color)
	Audio.play_sfx("shield")
	Audio.vibrate(30)


# ---------------------------------------------------------------- shield

func _on_shield_requested() -> void:
	if _ended or _paused or _leaving:
		return
	if player.try_activate_shield():
		touch.set_shield_ready(false)


func _on_shield_activated() -> void:
	Audio.play_sfx("shield")
	Audio.vibrate(25)
	effects.burst(player.position, UITheme.CYAN)


func _on_shield_blocked() -> void:
	effects.burst(player.position, UITheme.CYAN)
	Audio.play_sfx("shield")
	Audio.vibrate(40)


func _on_shield_state(active: bool, cooldown_left: float) -> void:
	hud.set_shield_state(active, cooldown_left)
	touch.set_shield_ready(not active and cooldown_left <= 0.001)


# ---------------------------------------------------------------- score

func _on_milestone(value: int) -> void:
	if _ended:
		return
	hud.show_milestone(value)
	Audio.play_sfx("milestone")


# ---------------------------------------------------------------- ending

func _on_player_hit() -> void:
	_end_run(false)


func _end_run(won: bool) -> void:
	if _ended or _leaving:
		return
	_ended = true
	score.stop()
	spawner.freeze_all()
	player.freeze()
	touch.set_enabled(false)
	touch.set_shield_ready(false)
	hud.set_pause_visible(false)
	hud.set_shield_state(false, 0.0)

	if won:
		Audio.play_sfx("milestone")
		Audio.vibrate(40)
	else:
		Audio.play_sfx("hit")
		Audio.vibrate(90)
		effects.burst(player.position, UITheme.MAGENTA)
		hud.flash_damage()

	var is_new_best := Save.submit_run(GameState.mode_key(), score.score, score.elapsed)
	GameState.record_result(score.score, score.elapsed, is_new_best, won)
	var best := Save.get_best(GameState.mode_key())
	hud.set_best(best)

	await get_tree().create_timer(0.85, false).timeout
	if not is_inside_tree() or _leaving:
		return
	game_over.show_result(
		score.score, best, is_new_best, won, score.elapsed,
		GameConfig.mode_label(_mode), _goal)


# ---------------------------------------------------------------- pause

func _on_pause_requested() -> void:
	_pause()


func _pause() -> void:
	if _ended or _paused or _leaving:
		return
	_paused = true
	Audio.pause_music(true)
	touch.set_enabled(false)
	pause_menu.open(Save.get_best(GameState.mode_key()))
	get_tree().paused = true


func _resume() -> void:
	if not _paused or _leaving:
		return
	_paused = false
	get_tree().paused = false
	Audio.pause_music(false)
	pause_menu.close()
	touch.set_enabled(true)
	touch.set_shield_ready(true)


# ---------------------------------------------------------------- transitions

func _restart() -> void:
	if _leaving:
		return
	_leaving = true
	if get_tree().paused:
		get_tree().paused = false
	Audio.pause_music(false)
	fade.play_out()
	await fade.faded_out
	var error := get_tree().reload_current_scene()
	if error != OK:
		push_error("Could not restart the run (error %d)." % error)


func _go_menu() -> void:
	if _leaving:
		return
	_leaving = true
	if get_tree().paused:
		get_tree().paused = false
	Audio.pause_music(false)
	touch.set_enabled(false)
	fade.play_out()
	await fade.faded_out
	var error := get_tree().change_scene_to_file(MENU_SCENE)
	if error != OK:
		push_error("Could not open the main menu (error %d)." % error)
