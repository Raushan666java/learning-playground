class_name PauseMenu
extends CanvasLayer
## Pause sheet. It does not pause the tree itself - the game manager owns that
## state - but it does own the resume/restart/menu requests and the sound toggles.

signal resume_pressed
signal replay_pressed
signal menu_pressed

@onready var root: Control = $Root
@onready var best_label: Label = $Root/Panel/VBox/BestLabel
@onready var resume_button: Button = $Root/Panel/VBox/ResumeButton
@onready var replay_button: Button = $Root/Panel/VBox/ReplayButton
@onready var menu_button: Button = $Root/Panel/VBox/MenuButton
@onready var music_button: Button = $Root/Panel/VBox/ToggleRow/MusicButton
@onready var sfx_button: Button = $Root/Panel/VBox/ToggleRow/SfxButton
@onready var hint_label: Label = $Root/Panel/VBox/HintLabel


func _ready() -> void:
	UITheme.apply(root)
	root.visible = false

	resume_button.pressed.connect(_on_resume)
	replay_button.pressed.connect(_on_replay)
	menu_button.pressed.connect(_on_menu)
	music_button.pressed.connect(_on_music)
	sfx_button.pressed.connect(_on_sfx)
	Settings.changed.connect(_on_setting_changed)

	if OS.has_feature("mobile"):
		hint_label.text = "Tap Resume to continue"
	else:
		hint_label.text = "Esc or P to resume"
	_refresh_toggles()


func open(best: int) -> void:
	best_label.text = "BEST  %d" % maxi(0, best)
	_refresh_toggles()
	root.visible = true
	resume_button.grab_focus()


func close() -> void:
	root.visible = false


func is_open() -> bool:
	return root.visible


func _on_resume() -> void:
	Audio.play_sfx("click")
	resume_pressed.emit()


func _on_replay() -> void:
	Audio.play_sfx("click")
	replay_pressed.emit()


func _on_menu() -> void:
	Audio.play_sfx("click")
	menu_pressed.emit()


func _on_music() -> void:
	Settings.toggle_music()
	Audio.play_sfx("click")
	_refresh_toggles()


func _on_sfx() -> void:
	Settings.toggle_sfx()
	Audio.play_sfx("click")
	_refresh_toggles()


func _on_setting_changed(_key: String, _value: Variant) -> void:
	_refresh_toggles()


func _refresh_toggles() -> void:
	music_button.text = "Music %s" % ("on" if Settings.music > 0.001 else "off")
	sfx_button.text = "Sound %s" % ("on" if Settings.sfx > 0.001 else "off")


func _unhandled_input(event: InputEvent) -> void:
	if not root.visible:
		return
	if event.is_action_pressed("pause") or event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		_on_resume()
