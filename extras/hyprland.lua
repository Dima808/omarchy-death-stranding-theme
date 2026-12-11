-- Death Stranding (Chiral): Death Stranding-inspired look. Sharp corners, thin gold strand borders.
-- Three stops (gold → cyan → gold) so the rotating "strand" reads as a moving highlight.
local active = { colors = { "rgba(f2a83bff)", "rgba(7fd8f2ee)", "rgba(f2a83bff)" }, angle = 135 }
local inactive = "rgba(252b30ff)"
hl.config({
  general = { gaps_in = 5, gaps_out = 12, border_size = 2,
    col = { active_border = active, inactive_border = inactive } },
  group = { col = { border_active = active, border_inactive = inactive } },
  decoration = {
    rounding = 3, rounding_power = 2,
    active_opacity = 1.0, inactive_opacity = 0.94,
    blur = { enabled = true, size = 6, passes = 2, new_optimizations = true, noise = 0.03, vibrancy = 0.2 },
    shadow = { enabled = true, range = 18, render_power = 3, color = "rgba(000000aa)", color_inactive = "rgba(00000055)" },
  },
})
hl.curve("chiralEase", { type = "bezier", points = { { 0.16, 1 }, { 0.3, 1 } } })
hl.curve("chiralSnap", { type = "bezier", points = { { 0.7, 0 }, { 0.84, 0 } } })
hl.animation({ leaf = "windowsIn", enabled = true, speed = 3.2, bezier = "chiralEase", style = "popin 92%" })
hl.animation({ leaf = "windowsOut", enabled = true, speed = 2.4, bezier = "chiralSnap", style = "popin 92%" })
hl.animation({ leaf = "windowsMove", enabled = true, speed = 3, bezier = "chiralEase" })
hl.animation({ leaf = "border", enabled = true, speed = 6, bezier = "chiralEase" })
hl.animation({ leaf = "fade", enabled = true, speed = 3, bezier = "chiralEase" })
hl.animation({ leaf = "workspaces", enabled = true, speed = 3.4, bezier = "chiralEase", style = "slidefade 12%" })

-- «Живая нить»: the active border gradient slowly circles the window (~9 s per turn).
-- Remove this line to stop the rotation (it keeps the GPU redrawing borders).
hl.animation({ leaf = "borderangle", enabled = true, speed = 90, bezier = "linear", style = "loop" })

-- Menus, launcher and notifications pop in on the Chiral curve and snap out.
hl.animation({ leaf = "layersIn", enabled = true, speed = 3, bezier = "chiralEase", style = "popin 94%" })
hl.animation({ leaf = "layersOut", enabled = true, speed = 1.8, bezier = "chiralSnap", style = "fade" })
hl.animation({ leaf = "fadeLayersIn", enabled = true, speed = 2.6, bezier = "chiralEase" })
hl.animation({ leaf = "fadeLayersOut", enabled = true, speed = 1.6, bezier = "chiralSnap" })
