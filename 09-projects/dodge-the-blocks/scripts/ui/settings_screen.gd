extends Control
## Standalone settings screen. Every change is written to user:// immediately,
## so leaving with the Android back gesture never loses a preference.

const MENU_SCENE := "res://scenes/main_menu.tscn"

@onready var fade: ScreenFade = $FadeLayer/Fade
@onready var margin: MarginContainer = $Margin
@onready var music_slider: HSlider = $Margin/Content/MusicRow/MusicSlider
@onready var sfx_slider: HSlider = $Margin/Content/SfxRow/SfxSlider
@onready var music_value: Label = $Margin/Content/MusicRow/ValueLabel
@onready var sfx_value: Label = $Margin/Content/SfxRow/ValueLabel
@onready var vibrate_button: Button = $Margin/Content/VibrateButton
@onready var touch_button: Button = $Margin/Content/TouchButton
@onready var back_button: Button = $Margin/Content/BackButton
@onready var footer: Label = $Margin/Content/Footer

var _syncing := false
var _leaving := false


func _ready() -> void:
	UITheme.apply(self)
	get_viewport().size_changed.connect(_apply_safe_area)
	_apply_safe_area()

	music_slider.value = Settings.music * 100.0
	sfx_slider.value = Settings.sfx * 100.0
	_update_value_labels()

	music_slider.value_changed.connect(_on_music_changed)
	sfx_slider.value_changed.connect(_on_sfx_changed)
	vibrate_button.pressed.connect(_on_vibrate_pressed)
	touch_button.pressed.connect(_on_touch_pressed)
	back_button.pressed.connect(_on_back_pressed)
	Settings.changed.connect(_on_setting_changed)

	footer.text = "Dodge the Blocks v%s - saved automatically" % str(
		ProjectSettings.get_setting("application/config/version", "1.0.0"))
	_refresh_toggles()
	back_button.grab_focus()
	Audio.play_music()


func _apply_safe_area() -> void:
	if margin == null:
		return
	var insets := SafeArea.insets(get_viewport_rect().size)
	margin.offset_left = 48.0 + float(insets["left"])
	margin.offset_right = -48.0 - float(insets["right"])
	margin.offset_top = 48.0 + float(insets["top"])
	margin.offset_bottom = -48.0 - float(insets["bottom"])


func _update_value_labels() -> void:
	music_value.text = "%d%%" % int(round(music_slider.value))
	sfx_value.text = "%d%%" % int(round(sfx_slider.value))


func _refresh_toggles() -> void:
	vibrate_button.text = "Vibration: %s" % ("on" if Settings.vibrate else "off")
	touch_button.text = "Touch buttons: %s" % ("on" if Settings.touch_controls else "off")


func _on_music_changed(value: float) -> void:
	if _syncing:
		return
	music_value.text = "%d%%" % int(round(value))
	Settings.set_music(value / 100.0)


func _on_sfx_changed(value: float) -> void:
	if _syncing:
		return
	sfx_value.text = "%d%%" % int(round(value))
	Settings.set_sfx(value / 100.0)


func _on_vibrate_pressed() -> void:
	Settings.toggle_vibrate()
	Audio.play_sfx("click")
	Audio.vibrate(25)
	_refresh_toggles()


func _on_touch_pressed() -> void:
	Settings.toggle_touch_controls()
	Audio.play_sfx("click")
	_refresh_toggles()


func _on_setting_changed(key: String, value: Variant) -> void:
	if key == "vibrate" or key == "touch_controls":
		_refresh_toggles()
		return
	if key != "music" and key != "sfx":
		return
	_syncing = true
	if key == "music":
		music_slider.value = float(value) * 100.0
	else:
		sfx_slider.value = float(value) * 100.0
	_update_value_labels()
	_syncing = false


# ---------------------------------------------------------------- navigation

func _on_back_pressed() -> void:
	if _leaving:
		return
	_leaving = true
	Audio.play_sfx("click")
	back_button.disabled = true
	fade.play_out()
	await fade.faded_out
	var error := get_tree().change_scene_to_file(MENU_SCENE)
	if error != OK:
		push_error("Could not return to the menu (error %d)." % error)
		_leaving = false
		back_button.disabled = false
		fade.play_in(0.15)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel") and not _leaving:
		_on_back_pressed()
		get_viewport().set_input_as_handled()
