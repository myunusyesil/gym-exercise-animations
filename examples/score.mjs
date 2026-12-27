// Usage: GYMCHECK_API_KEY=your_key node examples/score.mjs
import { readFile } from 'node:fs/promises'

const key = process.env.GYMCHECK_API_KEY
if (!key) {
  console.error('Set GYMCHECK_API_KEY first. Get a key at https://gymcheckapp.com/en/developers')
  process.exit(1)
}

const program = await readFile(new URL('./program.json', import.meta.url), 'utf8')
const res = await fetch('https://gymcheckapp.com/api/v1/score', {
  method: 'POST',
  headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
  body: program,
})
const data = await res.json()

if (!res.ok) {
  console.error(`${res.status} ${data.error?.code}: ${data.error?.message}`)
  process.exit(1)
}

console.log(`Score: ${data.overall}/100`)
console.log(data.sub_scores)
for (const r of data.recommendations) console.log(`- ${r.message}`)
