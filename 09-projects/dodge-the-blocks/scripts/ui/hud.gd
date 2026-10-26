class_name Hud
extends Control
## Gameplay heads-up display. Purely presentational: it listens to signals and
## never touches gameplay state, so the game manager stays the only authority.

signal pause_pressed

@onready var score_box: VBoxContainer = $ScoreBox
@onready var score_label: Label = $ScoreBox/ScoreLabel
@onready var best_label: Label = $ScoreBox/BestLabel
@onready var pause_button: Button = $PauseButton
@onready var challenge_box: VBoxContainer = $ChallengeBox
@onready var challenge_label: Label = $ChallengeBox/ChallengeLabel
@onready var challenge_bar: ProgressBar = $ChallengeBox/ChallengeBar
@onready var shield_pill: PanelContainer = $ShieldPill
@onready var shield_label: Label = $ShieldPill/ShieldLabel
@onready var milestone_label: Label = $MilestoneLabel
@onready var bonus_label: Label = $BonusLabel
@onready var damage_flash: ColorRect = $DamageFlash

var _goal := 0.0
var _safe_top := 0.0
var _safe_left := 0.0
var _safe_right := 0.0
var _shield_base_top := 118.0
var _last_challenge_tenths := -1
var _last_shield_text := ""

var _shield_ready_style: StyleBoxFlat
var _shield_active_style: StyleBoxFlat
var _shield_charging_style: StyleBoxFlat

var _score_tween: Tween
var _milestone_tween: Tween
var _bonus_tween: Tween
var _flash_tween: Tween


func _ready() -> void:
	UITheme.apply(self)
	pause_button.pressed.connect(_on_pause_pressed)
	get_viewport().size_changed.connect(_apply_safe_area)

	_shield_ready_style = _pill_style(UITheme.CYAN)
	_shield_active_style = _pill_style(UITheme.AMBER)
	_shield_charging_style = _pill_style(Color("39445f"))

	damage_flash.color = Color(UITheme.DANGER.r, UITheme.DANGER.g, UITheme.DANGER.b, 0.0)
	milestone_label.modulate.a = 0.0
	bonus_label.modulate.a = 0.0
	_apply_safe_area()


func _pill_style(border: Color) -> StyleBoxFlat:
	var style := StyleBoxFlat.new()
	style.bg_color = Color(0.07, 0.09, 0.16, 0.86)
	style.border_color = border
	style.set_border_width_all(2)
	style.set_corner_radius_all(18)
	style.content_margin_left = 16.0
	style.content_margin_right = 16.0
	style.content_margin_top = 7.0
	style.content_margin_bottom = 7.0
	return style


func _apply_safe_area() -> void:
	var insets := SafeArea.insets(get_viewport_rect().size)
	_safe_top = float(insets["top"])
	_safe_left = float(insets["left"])
	_safe_right = float(insets["right"])

	score_box.offset_left = 32.0 + _safe_left
	score_box.offset_top = 24.0 + _safe_top
	pause_button.offset_top = 30.0 + _safe_top
	pause_button.offset_right = -32.0 - _safe_right

	challenge_box.offset_top = 116.0 + _safe_top
	challenge_box.offset_bottom = 170.0 + _safe_top
	_position_shield()


func _position_shield() -> void:
	var top := _shield_base_top + _safe_top
	shield_pill.offset_top = top
	shield_pill.offset_bottom = top + 40.0


func _on_pause_pressed() -> void:
	Audio.play_sfx("click")
	pause_pressed.emit()


# ---------------------------------------------------------------- run setup

func setup_mode(mode: int) -> void:
	_goal = GameConfig.goal_time(mode)
	challenge_box.visible = _goal > 0.0
	_shield_base_top = 176.0 if _goal > 0.0 else 118.0
	_position_shield()
	set_challenge_progress(0.0, _goal)
	_last_challenge_tenths = -1
	set_score(0, 0)
	set_shield_state(false, 0.0)
	set_pause_visible(true)

	damage_flash.color.a = 0.0
	milestone_label.modulate.a = 0.0
	milestone_label.text = ""
	bonus_label.modulate.a = 0.0
	bonus_label.text = ""


func set_best(value: int) -> void:
	best_label.text = "BEST  %d" % maxi(0, value)


func set_pause_visible(value: bool) -> void:
	pause_button.visible = value


# ---------------------------------------------------------------- score

func set_score(value: int, gained: int) -> void:
	score_label.text = str(maxi(0, value))
	if gained <= 0:
		return
	score_label.pivot_offset = score_label.size * 0.5
	if _score_tween != null and _score_tween.is_valid():
		_score_tween.kill()
	score_label.scale = Vector2.ONE * 1.14
	_score_tween = create_tween()
	_score_tween.tween_property(score_label, "scale", Vector2.ONE, 0.16) \
		.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func show_bonus(points: int) -> void:
	bonus_label.text = "+%d" % maxi(0, points)
	bonus_label.position = Vector2(36.0 + _safe_left, 156.0 + _safe_top)
	bonus_label.modulate.a = 0.0
	if _bonus_tween != null and _bonus_tween.is_valid():
		_bonus_tween.kill()
	_bonus_tween = create_tween()
	_bonus_tween.set_parallel(true)
	_bonus_tween.tween_property(bonus_label, "modulate:a", 1.0, 0.10)
	_bonus_tween.tween_property(bonus_label, "position:y", bonus_label.position.y - 30.0, 0.55)
	_bonus_tween.set_parallel(false)
	_bonus_tween.tween_property(bonus_label, "modulate:a", 0.0, 0.25)


func show_milestone(value: int) -> void:
	milestone_label.text = "%d!" % value
	milestone_label.pivot_offset = milestone_label.size * 0.5
	milestone_label.scale = Vector2.ONE * 0.72
	milestone_label.modulate.a = 0.0
	if _milestone_tween != null and _milestone_tween.is_valid():
		_milestone_tween.kill()
	_milestone_tween = create_tween()
	_milestone_tween.tween_property(milestone_label, "modulate:a", 1.0, 0.12)
	_milestone_tween.parallel().tween_property(milestone_label, "scale", Vector2.ONE, 0.22) \
		.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	_milestone_tween.tween_interval(0.55)
	_milestone_tween.tween_property(milestone_label, "modulate:a", 0.0, 0.35)


func flash_damage() -> void:
	if _flash_tween != null and _flash_tween.is_valid():
		_flash_tween.kill()
	damage_flash.color = Color(UITheme.DANGER.r, UITheme.DANGER.g, UITheme.DANGER.b, 0.34)
	_flash_tween = create_tween()
	_flash_tween.tween_property(damage_flash, "color:a", 0.0, 0.45) \
		.set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)


# ---------------------------------------------------------------- challenge

func set_challenge_progress(elapsed: float, goal: float) -> void:
	if goal <= 0.0:
		return
	var safe_elapsed := clampf(elapsed, 0.0, goal)
	challenge_bar.value = (safe_elapsed / goal) * 100.0
	var tenths := int(safe_elapsed * 10.0)
	if tenths == _last_challenge_tenths:
		return
	_last_challenge_tenths = tenths
	challenge_label.text = "CHALLENGE   %.1f / %.0f s" % [safe_elapsed, goal]


# ---------------------------------------------------------------- shield

func set_shield_state(active: bool, cooldown_left: float) -> void:
	var text := "SHIELD READY"
	var style := _shield_ready_style
	var color := UITheme.CYAN

	if active:
		text = "SHIELD ACTIVE"
		style = _shield_active_style
		color = UITheme.AMBER
	elif cooldown_left > 0.05:
		text = "SHIELD  %.0fs" % ceilf(cooldown_left)
		style = _shield_charging_style
		color = UITheme.MUTED

	shield_pill.add_theme_stylebox_override("panel", style)
	shield_label.add_theme_color_override("font_color", color)
	if text != _last_shield_text:
		shield_label.text = text
		_last_shield_text = text
