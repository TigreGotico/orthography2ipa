-- Check interpreter.lua against IR conformance vector files (section 8.4).
--
--   luajit scripts/ir_lua_conformance.lua tests/conformance/ir-v1/*.jsonl
--
-- A "case" line is a transcription and a "syllables" line the written
-- syllables of S5, and a "syllable_text" line the syllabified text with the
-- stressed syllable of each word. For each file it prints N in, N pass and every failed
-- case, then a total.
-- The exit status is 1 when a case fails.
local here = (arg[0]:match("^(.*)/[^/]*$") or ".")
package.path = here .. "/../orthography2ipa/ir/?.lua;" .. package.path
local M = require("interpreter")

local function same(a, b)
  if #a ~= #b then return false end
  for i = 1, #a do if a[i] ~= b[i] then return false end end
  return true
end

local function cps(t) return table.concat(t, " ") end

local total, passed = 0, 0
for i = 1, #arg do
  local f = assert(io.open(arg[i], "rb"))
  local it, err
  local n, ok = 0, 0
  for line in f:lines() do
    local rec = M.json_decode(line)
    if rec.kind == "ir" then
      local good, res = pcall(M.new, rec.ir)
      if good then it, err = res, nil else it, err = nil, tostring(res) end
    else
      n = n + 1
      local good, res
      if not it then
        good, res = false, err
      elseif rec.kind == "syllables" then
        good, res = pcall(function()
          local out = {}
          for k, s in ipairs(it:syllables(M.from_cps(rec.input))) do out[k] = M.to_cps(s) end
          return out
        end)
      elseif rec.kind == "syllable_text" then
        local stressed
        good, res, stressed = pcall(it.syllabify_text_cps, it, rec.input, rec.mode)
        if good then res = {res, stressed} end
      else
        good, res = pcall(it.transcribe_cps, it, rec.input, 1)
      end
      local pass
      if rec.expect_error then
        pass = not good and string.find(tostring(res), rec.expect_error, 1, true) ~= nil
      elseif rec.kind == "syllables" then
        pass = good and #res == #rec.expect
        for k = 1, pass and #res or 0 do pass = pass and same(res[k], rec.expect[k]) end
        if good then
          local parts = {}
          for k, s in ipairs(res) do parts[k] = cps(s) end
          res = {table.concat(parts, " | ")}
        end
      elseif rec.kind == "syllable_text" then
        pass = good and same(res[1], rec.expect) and same(res[2], rec.stressed)
        if good then res = {cps(res[1]) .. " | " .. table.concat(res[2], " ")} end
      else
        pass = good and same(res, rec.expect)
      end
      if pass then
        ok = ok + 1
      else
        io.write(("  FAIL %s case %d: input [%s] got %s\n"):format(arg[i], n, cps(rec.input),
          good and ("[" .. cps(res) .. "]") or ("error " .. tostring(res))))
      end
    end
  end
  f:close()
  io.write(("%s: N in %d, N pass %d, N fail %d\n"):format(arg[i], n, ok, n - ok))
  total, passed = total + n, passed + ok
end
io.write(("total: files %d, N in %d, N pass %d, N fail %d\n"):format(#arg, total, passed, total - passed))
os.exit(passed == total and 0 or 1)
