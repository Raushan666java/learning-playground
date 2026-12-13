class_name GameOverScreen
extends CanvasLayer
## Result sheet. Shows score, best, a new-record badge and (when an ad SDK is
## actually integrated) an optional rewarded revive. With ads disabled the
## revive button stays hidden - there is no fake ad flow.

signal replay_pressed
signal menu_pressed
signal revive_pressed

@onready var root: Control = $Root
@onready var title_label: Label = $Root/Panel/VBox/Title
@onready var mode_label: Label = $Root/Panel/VBox/ModeLabel
@onready var score_label: Label = $Root/Panel/VBox/ScoreLabel
@onready var time_label: Label = $Root/Panel/VBox/TimeLabel
@onready var best_label: Label = $Root/Panel/VBox/BestLabel
@onready var new_best_label: Label = $Root/Panel/VBox/NewBestLabel
@onready var objective_label: Label = $Root/Panel/VBox/ObjectiveLabel
@onready var replay_button: Button = $Root/Panel/VBox/ReplayButton
@onready var revive_button: Button = $Root/Panel/VBox/ReviveButton
@onready var menu_button: Button = $Root/Panel/VBox/MenuButton


func _ready() -> void:
	UITheme.apply(root)
	root.visible = false
	root.modulate.a = 0.0

	replay_button.pressed.connect(_on_replay)
	menu_button.pressed.connect(_on_menu)
	revive_button.pressed.connect(_on_revive)
	revive_button.visible = Monetization.reward_revive_available()


func show_result(score: int, best: int, is_new_best: bool, won: bool,
		elapsed: float, mode_name: String, goal: float) -> void:
	title_label.text = "CHALLENGE COMPLETE" if won else "GAME OVER"
	title_label.add_theme_color_override("font_color", UITheme.CYAN if won else UITheme.MAGENTA)
	title_label.add_theme_font_size_override("font_size", 38 if won else 52)
	mode_label.text = mode_name.to_upper()
	score_label.text = str(maxi(0, score))
	time_label.text = "Survived  %.1f s" % maxf(0.0, elapsed)
	best_label.text = "BEST  %d" % maxi(0, best)
	new_best_label.visible = is_new_best
	revive_button.visible = Monetization.reward_revive_available()

	if goal > 0.0:
		objective_label.visible = true
		if won:
			objective_label.text = "Objective reached: survive %.0f seconds" % goal
		else:
			objective_label.text = "Objective: survive %.0f seconds" % goal
	else:
		objective_label.visible = false

	root.visible = true
	root.modulate.a = 0.0
	var tween := create_tween()
	tween.tween_property(root, "modulate:a", 1.0, 0.26).set_trans(Tween.TRANS_SINE)
	replay_button.grab_focus()


func _on_replay() -> void:
	Audio.play_sfx("click")
	replay_pressed.emit()


func _on_menu() -> void:
	Audio.play_sfx("click")
	menu_pressed.emit()


func _on_revive() -> void:
	if not Monetization.reward_revive_available():
		return
	revive_button.disabled = true
	Monetization.request_rewarded_revive(_on_revive_finished)


func _on_revive_finished(success: bool) -> void:
	revive_button.disabled = false
	if success:
		revive_pressed.emit()
