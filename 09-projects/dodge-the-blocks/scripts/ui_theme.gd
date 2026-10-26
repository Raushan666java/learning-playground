class_name UITheme
extends RefCounted
## Builds the game's theme once and hands it to every screen.
##
## Doing this in code instead of a .tres keeps the palette in one place: change
## CYAN here and every button, heading and highlight follows.

const BG_TOP := Color("18213b")
const BG_BOTTOM := Color("080b14")
const PANEL := Color("141b2e")
const PANEL_LIGHT := Color("1d2740")
const CYAN := Color("35e0d0")
const MAGENTA := Color("ff4d8d")
const AMBER := Color("ffc24b")
const INK := Color("eef3ff")
const MUTED := Color("93a0bf")
const DANGER := Color("ff5f6d")

static var _theme: Theme


static func get_theme() -> Theme:
	if _theme == null:
		_theme = _build()
	return _theme


static func apply(control: Control) -> void:
	control.theme = get_theme()


static func _box(fill: Color, border: Color, border_width: int, radius: int) -> StyleBoxFlat:
	var box := StyleBoxFlat.new()
	box.bg_color = fill
	box.border_color = border
	box.set_border_width_all(border_width)
	box.set_corner_radius_all(radius)
	box.content_margin_left = 22
	box.content_margin_right = 22
	box.content_margin_top = 14
	box.content_margin_bottom = 14
	return box


static func _build() -> Theme:
	var theme := Theme.new()
	theme.default_font_size = 22

	# ---- Button (secondary style) ----
	theme.set_stylebox("normal", "Button", _box(PANEL_LIGHT, Color("2f3d63"), 2, 16))
	theme.set_stylebox("hover", "Button", _box(Color("26345a"), CYAN, 2, 16))
	theme.set_stylebox("pressed", "Button", _box(Color("10162a"), CYAN, 3, 16))
	theme.set_stylebox("focus", "Button", _box(Color(0, 0, 0, 0), CYAN, 2, 16))
	theme.set_stylebox("disabled", "Button", _box(Color("12182a"), Color("222a40"), 2, 16))
	theme.set_color("font_color", "Button", INK)
	theme.set_color("font_hover_color", "Button", Color.WHITE)
	theme.set_color("font_pressed_color", "Button", CYAN)
	theme.set_color("font_disabled_color", "Button", Color("5a6480"))
	theme.set_font_size("font_size", "Button", 24)

	# ---- PrimaryButton variation (the one you want tapped) ----
	theme.set_type_variation("PrimaryButton", "Button")
	theme.set_stylebox("normal", "PrimaryButton", _box(AMBER, Color("ffd98a"), 2, 16))
	theme.set_stylebox("hover", "PrimaryButton", _box(Color("ffd166"), Color.WHITE, 2, 16))
	theme.set_stylebox("pressed", "PrimaryButton", _box(Color("e8a72f"), Color.WHITE, 3, 16))
	theme.set_stylebox("focus", "PrimaryButton", _box(Color(0, 0, 0, 0), Color.WHITE, 2, 16))
	theme.set_color("font_color", "PrimaryButton", Color("241703"))
	theme.set_color("font_hover_color", "PrimaryButton", Color("1a1002"))
	theme.set_color("font_pressed_color", "PrimaryButton", Color("1a1002"))
	theme.set_font_size("font_size", "PrimaryButton", 28)

	# ---- Mode buttons: compact ----
	theme.set_type_variation("ModeButton", "Button")
	theme.set_font_size("font_size", "ModeButton", 20)
	for state in ["normal", "hover", "pressed", "focus", "disabled"]:
		var base: StyleBoxFlat = theme.get_stylebox(state, "Button").duplicate()
		base.content_margin_left = 10
		base.content_margin_right = 10
		base.content_margin_top = 12
		base.content_margin_bottom = 12
		base.set_corner_radius_all(12)
		theme.set_stylebox(state, "ModeButton", base)
	theme.set_color("font_color", "ModeButton", MUTED)
	theme.set_color("font_pressed_color", "ModeButton", Color("241703"))
	theme.set_stylebox("pressed", "ModeButton", _box(AMBER, AMBER, 2, 12))
	theme.set_stylebox("hover", "ModeButton", _box(Color("26345a"), AMBER, 2, 12))

	# ---- Labels ----
	theme.set_color("font_color", "Label", INK)
	theme.set_font_size("font_size", "Label", 22)

	# ---- Panel ----
	var panel := StyleBoxFlat.new()
	panel.bg_color = Color(0.07, 0.09, 0.16, 0.96)
	panel.border_color = Color("2b3654")
	panel.set_border_width_all(2)
	panel.set_corner_radius_all(22)
	panel.content_margin_left = 28
	panel.content_margin_right = 28
	panel.content_margin_top = 26
	panel.content_margin_bottom = 26
	theme.set_stylebox("panel", "PanelContainer", panel)

	# ---- Progress bar (challenge objective) ----
	var bar_bg := StyleBoxFlat.new()
	bar_bg.bg_color = Color("10162a")
	bar_bg.set_corner_radius_all(8)
	var bar_fill := StyleBoxFlat.new()
	bar_fill.bg_color = CYAN
	bar_fill.set_corner_radius_all(8)
	theme.set_stylebox("background", "ProgressBar", bar_bg)
	theme.set_stylebox("fill", "ProgressBar", bar_fill)

	# ---- Slider ----
	var slider_bg := StyleBoxFlat.new()
	slider_bg.bg_color = Color("1b2440")
	slider_bg.set_corner_radius_all(6)
	slider_bg.content_margin_top = 6
	slider_bg.content_margin_bottom = 6
	theme.set_stylebox("slider", "HSlider", slider_bg)
	var slider_fill := StyleBoxFlat.new()
	slider_fill.bg_color = CYAN
	slider_fill.set_corner_radius_all(6)
	slider_fill.content_margin_top = 6
	slider_fill.content_margin_bottom = 6
	theme.set_stylebox("grabber_area", "HSlider", slider_fill)
	theme.set_stylebox("grabber_area_highlight", "HSlider", slider_fill)

	return theme


## Convenience for labels created in code.
static func label(text: String, size: int, color: Color = INK) -> Label:
	var node := Label.new()
	node.text = text
	node.add_theme_font_size_override("font_size", size)
	node.add_theme_color_override("font_color", color)
	node.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	return node
