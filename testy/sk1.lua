local t = {}
local function add(s) t[#t+1] = s end
local function f(fmt, ...) add("   " .. nh.i18n_format(fmt, ...)) end
add(nh.language() .. ", vynechané položky: " .. select(2, nh.language()))
for _,n in ipairs{"uncursed lenses","blessed potion of healing","uncursed tin of spinach","corpse","egg","3 blessed candles","cursed pair of gauntlets of power","2 uncursed crystal plate mails"} do
  local ok,o = pcall(obj.new, n)
  if ok and o then local d = o:doname(true); add(n .. " => " .. d); f("You hit %s.", d); f("You begin bashing monsters with %s.", d); f("%s is locked.", d) end
end
local M = {"{f}veľká mačka","{m}divoký šakal","{m}kráľ škriatkov","{n}malé mláďa krokodíla","{f}ľudská zombie"}
nh.text(table.concat(t, "\n"))
