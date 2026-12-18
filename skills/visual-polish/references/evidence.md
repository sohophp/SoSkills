# Offline evidence contract v1 / 离线输入

Run Python 3.9+ from the installed skill directory. No dependencies.

```sh
python -B scripts/audit.py input.json output-dir
```

Use a new output directory. Read report.json and report.html. Valid audits return 0 even for findings. Invalid input returns 2. UTF-8 JSON, example below. For acceptance set mode to "acceptance" and omit before and before_version. For regression provide both versions. One case per checkpoint and condition, e.g. separate IDs for each DPI. Use stable IDs across versions.

```json
{
  "schema": 1, "mode": "regression", "title": "Dialog",
  "before_version": "A", "after_version": "B",
  "untested": ["Physical monitors"],
  "cases": [{
    "id": "dialog-144", "platform": "desktop", "steps": "Open dialog. Press Enter in a sandbox.",
    "checks": [
      {"id":"edge","kind":"bounds","target":"cancel","severity":"major","impact":"Exit clipped","advice":"Wrap actions"},
      {"id":"cover","kind":"overlap","target":"cancel","other":"hint","severity":"minor"},
      {"id":"focus","kind":"focus","expected":"cancel","severity":"critical","target":"cancel"},
      {"id":"enter","kind":"action","expected":"dismiss","severity":"critical"},
      {"id":"enabled","kind":"state","expected":false,"severity":"major"},
      {"id":"changed","kind":"transition","expected":[0,2],"severity":"major"}
    ],
    "before": {
      "conditions":{"dpi":144,"window":[400,300],"theme":"light","locale":"en"},
      "viewport":[0,0,400,300], "image":"a.png",
      "rects":{"cancel":[350,200,80,40],"hint":[300,200,70,20]},
      "observed":{"focus":"delete","enter":"delete","enabled":true,"changed":[0,0]}
    },
    "after": {
      "conditions":{"dpi":144,"window":[400,300],"theme":"light","locale":"en"},
      "viewport":[0,0,400,300], "image":"b.png",
      "rects":{"cancel":[300,210,80,40],"hint":[300,160,70,20]},
      "observed":{"focus":"cancel","enter":"dismiss","enabled":false,"changed":[0,2]}
    }
  }]
}
```

- Required root fields schema, mode, after_version, cases and before_version for regression. Optional title and untested (strings array). Each case requires unique id, platform (web, desktop, mobile, email), steps string and nonempty checks. Optional case fix string documents actual remediation. Keep the case and check inventory even when deleting evidence.
- A snapshot requires nonempty conditions object (include all relevant controls such as DPI, size, data, input sequence and theme). Use identical conditions and viewport for comparison. Missing or recursively empty conditions make measurements unknown. Unknown inferred IDs and misspelled snapshot fields are invalid. viewport and all rects are [x,y,width,height] in screenshot pixels, origin top left. Use full unclipped bounds. bounds checks containment in viewport or named container via optional other. overlap checks positive intersection with other. Optional tolerance in pixels defaults to 0. Supply only pairs where overlap matters. Intersection alone does not establish z-order. Touching edges pass. Tolerance applies to maximum single-edge overflow or the shorter intersection dimension.
- image is a local PNG relative to the input JSON directory. Optional for measurement. Set "require_image": true on a check or case for visual confirmation. Without a usable PNG a would-be pass becomes unknown. A measured failure still stands. Presence of an image alone never verifies a check. Missing images are disclosed. Omit private images or redact before use. No remote URLs or parent paths. Supply static PNGs up to 16 MB and 40 megapixels. The tool checks chunk structure and checksums, not decoded pixel content. Coordinates align to original pixels.
- Each check requires unique id within its case, kind and severity (critical, major, minor). Optional impact, advice, retest strings. bounds and overlap require target rect ID, overlap requires other. Other kinds compare expected to observed[check id] exactly. Use focus for focused ID, action for observed command, state for value (including disabled, visibility, default action, visual review), transition for ordered [from,to] or longer trace. Values are JSON strings, numbers, booleans or arrays, null or absent means unknown. Optional target on these kinds anchors annotations. Optional snapshot inferred array of check IDs marks indirect observations as unverified. Never substitute expected values for missing data.
- report.json has verdict (pass, conditional, fail, insufficient), untested and results. Each result includes case, id, severity, before and after (status pass/fail/unknown plus actual), change (fixed, remaining, new, unchanged, insufficient or current). Critical or major current failures block, then unknown required checks or unmatched comparisons prevent approval, then minor failures allow conditional acceptance. No score. Scope is limited to declared checks. No automatic discovery of omitted requirements.

中文速查：每个用例固定一个操作节点与环境，先列检查清单，再按版本记录实测。所有坐标均为原图像素的左、上、宽、高。键盘焦点、动作、状态和变化按检查 id 在 observed 填实测值。缺测留空，推断的检查 id 放入 inferred。图片放在输入文件同目录或其子目录。需要截图佐证时，在检查或用例中设置 "require_image": true。只验单版用 acceptance，回归用 regression。报告仅判定所列检查。
