extends Control
## Main menu: mode picker, best scores, sound toggles and the how-to-play sheet.
##
## Every scene transition goes through the fade overlay and a `_leaving` flag, so
## a double tap on PLAY can never launch two games.

const GAME_SCENE := "res://scenes/game.tscn"
const SETTINGS_SCENE := "res://scenes/settings.tscn"

@onready var fade: ScreenFade = $FadeLayer/Fade
@onready var content: VBoxContainer = $Content
@onready var play_button: Button = $Content/PlayButton
@onready var best_label: Label = $Content/BestLabel
@onready var mode_blurb: Label = $Content/ModeBlurb
@onready var how_to_button: Button = $Content/SecondaryRow/HowToButton
@onready var settings_button: Button = $Content/SecondaryRow/SettingsButton
@onready var music_button: Button = $Content/ToggleRow/MusicButton
@onready var sfx_button: Button = $Content/ToggleRow/SfxButton
@onready var vibrate_button: Button = $Content/ToggleRow/VibrateButton
@onready var how_to_overlay: Control = $HowToOverlay
@onready var how_to_close: Button = $HowToOverlay/Panel/VBox/CloseButton
@onready var version_label: Label = $Content/VersionLabel

var _mode_buttons: Array[Button] = []
var _leaving := false


func _ready() -> void:
	UITheme.apply(self)

	_mode_buttons = [
		$Content/ModeRow/ModeClassic,
		$Content/ModeRow/ModeChallenge,
		$Content/ModeRow/ModePractice,
	]
	for i in _mode_buttons.size():
		_mode_buttons[i].pressed.connect(_on_mode_pressed.bind(i))

	play_button.pressed.connect(_on_play_pressed)
	how_to_button.pressed.connect(_on_how_to_pressed)
	settings_button.pressed.connect(_on_settings_pressed)
	music_button.pressed.connect(_on_music_pressed)
	sfx_button.pressed.connect(_on_sfx_pressed)
	vibrate_button.pressed.connect(_on_vibrate_pressed)
	how_to_close.pressed.connect(_on_how_to_closed)

	Settings.changed.connect(_on_setting_changed)
	get_viewport().size_changed.connect(_apply_safe_area)
	_apply_safe_area()

	version_label.text = "v%s" % str(ProjectSettings.get_setting("application/config/version", "1.0.0"))
	_refresh_modes()
	_refresh_toggles()
	how_to_overlay.visible = false
	play_button.grab_focus()

	Audio.play_music()


func _notification(what: int) -> void:
	if what == NOTIFICATION_RESIZED:
		_apply_safe_area()


func _apply_safe_area() -> void:
	if content == null:
		return
	var insets := SafeArea.insets(get_viewport_rect().size)
	content.offset_top = 36.0 + float(insets["top"])
	content.offset_bottom = -36.0 - float(insets["bottom"])


# ---------------------------------------------------------------- display

func _refresh_modes() -> void:
	for i in _mode_buttons.size():
		_mode_buttons[i].button_pressed = (i == GameState.mode)
	best_label.text = "BEST  %d" % Save.get_best(GameState.mode_key())
	mode_blurb.text = GameConfig.mode_blurb(GameState.mode)


func _refresh_toggles() -> void:
	music_button.text = "Music %s" % ("on" if Settings.music > 0.001 else "off")
	sfx_button.text = "Sound %s" % ("on" if Settings.sfx > 0.001 else "off")
	vibrate_button.text = "Vibrate %s" % ("on" if Settings.vibrate else "off")


func _on_setting_changed(_key: String, _value: Variant) -> void:
	_refresh_toggles()


# ---------------------------------------------------------------- actions

func _on_mode_pressed(mode: int) -> void:
	if _leaving:
		return
	GameState.set_mode(mode)
	Audio.play_sfx("click")
	_refresh_modes()


func _on_play_pressed() -> void:
	if _leaving:
		return
	_leaving = true
	Audio.play_sfx("start")
	_set_buttons_enabled(false)
	fade.play_out()
	await fade.faded_out
	var error := get_tree().change_scene_to_file(GAME_SCENE)
	if error != OK:
		push_error("Could not open the game scene (error %d)." % error)
		_leaving = false
		_set_buttons_enabled(true)
		fade.play_in(0.15)


func _on_settings_pressed() -> void:
	if _leaving:
		return
	_leaving = true
	Audio.play_sfx("click")
	_set_buttons_enabled(false)
	fade.play_out()
	await fade.faded_out
	var error := get_tree().change_scene_to_file(SETTINGS_SCENE)
	if error != OK:
		push_error("Could not open the settings scene (error %d)." % error)
		_leaving = false
		_set_buttons_enabled(true)
		fade.play_in(0.15)


func _on_how_to_pressed() -> void:
	if _leaving:
		return
	Audio.play_sfx("click")
	how_to_overlay.visible = true
	how_to_close.grab_focus()


func _on_how_to_closed() -> void:
	Audio.play_sfx("click")
	how_to_overlay.visible = false
	play_button.grab_focus()


func _on_music_pressed() -> void:
	Settings.toggle_music()
	Audio.play_sfx("click")
	if Settings.music > 0.001:
		Audio.play_music()


func _on_sfx_pressed() -> void:
	Settings.toggle_sfx()
	Audio.play_sfx("click")


func _on_vibrate_pressed() -> void:
	Settings.toggle_vibrate()
	Audio.play_sfx("click")
	Audio.vibrate(25)


func _set_buttons_enabled(enabled: bool) -> void:
	for button in _mode_buttons:
		button.disabled = not enabled
	play_button.disabled = not enabled
	how_to_button.disabled = not enabled
	settings_button.disabled = not enabled
	music_button.disabled = not enabled
	sfx_button.disabled = not enabled
	vibrate_button.disabled = not enabled


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel") and how_to_overlay.visible:
		_on_how_to_closed()
		get_viewport().set_input_as_handled()
