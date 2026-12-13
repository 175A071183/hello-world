# Ghi chú AI (từ video đã lưu trên Facebook)

## Blender Agent Skills: AI tự làm 3D trong Blender (Kỹ sư 4.0, reel 1712600013795380)

- Bộ **28 skill** cho AI agent (Claude Code, Codex, Gemini CLI, Copilot, Cursor): modeling, UV, PBR,
  bake, rig, animation, export cho Unity/Unreal/Roblox, tự kiểm tra lỗi mesh.
- So sánh cùng model, cùng 1 câu lệnh, có skill và không có skill:
  1. Tường bê tông PBR 4K: có skill thì bake sẵn map ORM, dùng ngay trong game engine.
  2. Chăn rơi xuống giường: có skill thì vải caro, 2 gối, cache vải bake sẵn.
  3. Súng lục bắn + nạp đạn: 19 bộ phận có tên riêng, tự kiểm tra mesh.
  4. Lính game có rig: 128 khung 30fps (so với 56 khung 24fps), rig từ metarig, xuất FBX + GLB.
  5. Giảm còn ½ tam giác: mặt đè nhau 22 → 0, UV chồng 34% → 0,02%, kiểm tra FAIL → PASS.
- ⚠️ Mỗi bài chạy 1 lần, và chính tác giả bộ skill làm so sánh.

👉 Bài học: AI làm 3D tốt hơn hẳn khi có **skill/quy trình chuyên môn** đi kèm, nhất là ở các bước
"kỹ thuật" như bake, đặt tên bộ phận, kiểm tra mesh, export.
