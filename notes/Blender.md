# Ghi chú Blender (từ video đã lưu trên Facebook)

## 1. Noob vs Pro: làm bình gốm (BlendVerse, reel 1103191669425499)

**Noob:** thêm Circle → Tab → E (extrude) → S (scale) lặp lại từng vòng → khó đều, mất thời gian.

**Pro: vẽ biên dạng rồi xoay quanh trục (Spin)**
1. Edit → Preferences → Add-ons → bật **Extra Mesh Objects**.
2. Shift+A → Mesh → **Single Vert → Add Single Vert**.
3. Tab vào Edit Mode, nhìn **Right Orthographic** (Numpad 3).
4. Đặt 3D cursor ở gốc (tâm xoay). Dời đỉnh ra mép đáy bình.
5. Nhấn **E** nhiều lần (khoảng 8 lần) để vẽ đường viền nửa thân bình: đáy → bụng → cổ → miệng.
6. Chọn hết (**A**) → dùng **Spin** (thanh công cụ bên trái), **Steps 12**, trục **Z** → kéo đủ 360°.
   (Nếu mép nối bị trùng đỉnh: M → By Distance.)
7. Tab ra Object Mode → **Ctrl+1 / Ctrl+2** để thêm Subdivision Surface.
8. Chuột phải → **Shade Smooth**.
9. Add Modifier → **Solidify** (Thickness ~0.02 m) để thành có độ dày.
10. Subdivision Surface: Catmull-Clark, Levels 2 / Render 2.

👉 Ý chính: vật thể **tròn xoay** (bình, cốc, chai, quân cờ, chân đèn) → **vẽ 1 nửa biên dạng rồi Spin**,
không đùn từng vòng.

## 2. Noob vs Pro: quân tốt cờ vua (BlendVerse, reel 1412968560975544)

Video làm trong **Maya**, nhưng cùng ý tưởng:
- Noob: Cylinder → extrude/scale từng vòng cạnh theo ảnh tham chiếu.
- Pro: đặt ảnh tham chiếu → vẽ **đường cong theo viền** quân cờ → **Surfaces → Revolve** → xong.

Tương đương trong Blender:
- Cách 1: Single Vert + E vẽ viền → **Spin** (như mục 1).
- Cách 2: vẽ **Bezier Curve** theo viền → chuyển sang Mesh, hoặc dùng modifier **Screw** (Angle 360°, Axis Z).
- Ảnh tham chiếu: Shift+A → Image → Reference.

## 3. Sculpt chân dung nhân vật (Bhuwanesh M, reel 2072323203418537)

Chỉ đọc được tiêu đề ("3D Sculpting a Character Portrait Blender process"), chưa xem hình.
Quy trình phổ biến: khối cầu → Remesh/Dyntopo → Grab, Clay Strips, Draw (bật Symmetry X)
→ Crease, Inflate, Smooth → mắt bằng khối cầu riêng → Multires cho chi tiết nhỏ.
