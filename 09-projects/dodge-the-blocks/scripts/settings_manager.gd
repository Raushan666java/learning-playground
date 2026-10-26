extends Node
## Autoload: Settings
##
## Mirrors the settings block of the save file into typed properties, applies
## them to the audio buses, and tells the UI when something changed.

signal changed(key: String, value: Variant)

var music := 0.7
var sfx := 0.8
var vibrate := true
var touch_controls := true


func _ready() -> void:
	reload()


func reload() -> void:
	music = clampf(float(Save.get_setting("music", 0.7)), 0.0, 1.0)
	sfx = clampf(float(Save.get_setting("sfx", 0.8)), 0.0, 1.0)
	vibrate = bool(Save.get_setting("vibrate", true))
	touch_controls = bool(Save.get_setting("touch_controls", true))
	Audio.set_music_volume(music)
	Audio.set_sfx_volume(sfx)


func set_music(value: float) -> void:
	music = clampf(value, 0.0, 1.0)
	Audio.set_music_volume(music)
	Save.set_setting("music", music)
	changed.emit("music", music)


func set_sfx(value: float) -> void:
	sfx = clampf(value, 0.0, 1.0)
	Audio.set_sfx_volume(sfx)
	Save.set_setting("sfx", sfx)
	changed.emit("sfx", sfx)


func set_vibrate(value: bool) -> void:
	vibrate = value
	Save.set_setting("vibrate", vibrate)
	changed.emit("vibrate", vibrate)


func set_touch_controls(value: bool) -> void:
	touch_controls = value
	Save.set_setting("touch_controls", touch_controls)
	changed.emit("touch_controls", touch_controls)


## Handy for menu toggles: flips and persists in one call.
func toggle_music() -> void:
	set_music(0.0 if music > 0.001 else 0.7)


func toggle_sfx() -> void:
	set_sfx(0.0 if sfx > 0.001 else 0.8)


func toggle_vibrate() -> void:
	set_vibrate(not vibrate)


func toggle_touch_controls() -> void:
	set_touch_controls(not touch_controls)
