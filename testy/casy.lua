-- prepísané vety: jeden čas, datív a rod pri veciach príšer
local function m(n) return nh.i18n_term("monster", n, 1) end
local function o(n) return nh.i18n_term("object", n, 1) end
local t = {}
local function f(s, ...) t[#t+1] = nh.i18n_format(s, ...) end
for _, x in ipairs{"soldier ant","jackal","unicorn"} do
  f("%s %s rusts!", m(x), o("helmet")); f("%s %s rot away!", m(x), o("leather gloves"))
  f("%s %s is not affected by heat.", m(x), o("cloak")); f("%s %s looks completely rusted.", m(x), o("long sword"))
  f("%s %s falls off!", m(x), o("cloak")); f("%s %s is disintegrated!", m(x), o("shield of reflection"))
  f("%s seduces you and you take off your %s.", m(x), o("cloak")); f("%s drinks the lava and disappears.", m(x))
  f("As you open the bottle, %s emerges.", m(x)); f("You find %s posing as a statue.", m(x))
  f("%s vibrates violently and explodes!", o("wand")); f("%s calms down and picks up the gold.", m(x))
  f("The bottle crashes on the saddle of %s.", m(x)); f("%s vanishes, laughing about cowardly mortals.", m(x))
end
f("You realize you have made a mistake."); f("As you read the scroll, it disappears."); f("You choke, but recover your composure.")
nh.text(table.concat(t, "\n"))
