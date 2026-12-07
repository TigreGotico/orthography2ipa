-- A host program: luajit host.lua INTERPRETER.lua IR.json TEXT
-- It loads the interpreter and one IR, and prints the IPA of TEXT.
local interpreter_path, ir_path, text = arg[1], arg[2], arg[3]

local f = assert(io.open(ir_path, "rb"))
local json = f:read("*a")
f:close()

local interpreter = dofile(interpreter_path)
local it = interpreter.new(interpreter.json_decode(json))

-- The interpreter reads and writes arrays of code points.
local function to_codepoints(s)
  local cps, i = {}, 1
  while i <= #s do
    local b = s:byte(i)
    local n = b < 0x80 and 1 or b < 0xE0 and 2 or b < 0xF0 and 3 or 4
    local cp = n == 1 and b or b % (2 ^ (7 - n))
    for k = 1, n - 1 do cp = cp * 64 + s:byte(i + k) % 64 end
    cps[#cps + 1] = cp
    i = i + n
  end
  return cps
end

local function from_codepoints(cps)
  local out = {}
  for _, cp in ipairs(cps) do
    local c = cp < 0x80 and string.char(cp)
      or cp < 0x800 and string.char(0xC0 + math.floor(cp / 64), 0x80 + cp % 64)
      or cp < 0x10000 and string.char(0xE0 + math.floor(cp / 4096), 0x80 + math.floor(cp / 64) % 64, 0x80 + cp % 64)
      or string.char(0xF0 + math.floor(cp / 262144), 0x80 + math.floor(cp / 4096) % 64,
                     0x80 + math.floor(cp / 64) % 64, 0x80 + cp % 64)
    out[#out + 1] = c
  end
  return table.concat(out)
end

local beam_width = 1
print(from_codepoints(it:transcribe_cps(to_codepoints(text), beam_width)))
