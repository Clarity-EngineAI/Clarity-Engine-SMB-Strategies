"""Save one native generation without replacing another image; log actual sizes."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil
import struct
import subprocess
import sys

record_dir = Path(__file__).resolve().parent
made_dir = record_dir.parent
queue_path = record_dir / 'QUEUE.json'
queue = json.loads(queue_path.read_text())
number, source_name = sys.argv[1:]
item = next(row for row in queue if row['id'] == number)
source = Path(source_name)
destination = made_dir / item['image']
if destination.exists():
    raise SystemExit('Existing image preserved: ' + str(destination))
data = source.read_bytes()
if data[:8] != b'\x89PNG\r\n\x1a\n':
    raise SystemExit('Expected a PNG source')
native = list(struct.unpack('>II', data[16:24]))
expected = item['expected']
if abs((native[0] / native[1]) / (expected[0] / expected[1]) - 1) > 0.02:
    raise SystemExit('Wrong native aspect ratio: ' + str(native))
shutil.copy2(source, destination)
adjustment = 'None; native pixels match'
if native != expected:
    subprocess.run(['sips', '-z', str(expected[1]), str(expected[0]), str(destination)],
                   check=True, capture_output=True)
    adjustment = 'Dimension-only resampling from ' + str(native) + '; no extra source detail'
saved_data = destination.read_bytes()
saved = list(struct.unpack('>II', saved_data[16:24]))
assert saved == expected
item.update(status='Review', native=native, saved=saved, export_adjustment=adjustment,
            source=str(source), sha256=hashlib.sha256(saved_data).hexdigest(),
            saved_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            visual_check='Pending')
queue_path.write_text(json.dumps(queue, indent=2) + '\n')
lines = ['# Clarity Engine generated image log', '',
         '30 October 2026. CE-DAYLIGHT-MADE-20261030-b2a9. All generated images: Review.', '',
         'Every scene uses the same two untreated style references and PHOTOGRAPHER_LOCK.txt.',
         'Native originals remain at the recorded source paths. Export resampling does not add detail.', '',
         '| Image | Expected | Native | Saved | Export | Visual check |',
         '|---|---|---|---|---|---|']
for row in queue:
    size = lambda value: ' × '.join(map(str, value))
    exists = 'saved' in row
    label = '[' + row['image'] + '](' + row['image'] + ')' if exists else row['image']
    lines.append('| ' + ' | '.join([label, size(row['expected']),
                 size(row['native']) if exists else 'Pending',
                 size(row['saved']) if exists else 'Pending',
                 row.get('export_adjustment', 'Pending'), row.get('visual_check', 'Pending')]) + ' |')
lines += ['', 'Generation status: ' + str(sum('saved' in row for row in queue)) + ' of 12 saved.',
          'No image is approved for website use or publication. Picture 13 is excluded.', '']
(made_dir / 'MADE_LOG.md').write_text('\n'.join(lines))
print(json.dumps({'image': str(destination), 'native': native, 'saved': saved,
                  'export': adjustment, 'saved_count': sum('saved' in row for row in queue)}))
