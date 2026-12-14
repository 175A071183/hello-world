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

---

# Đợt 2: 12 video tiếp theo

## A. Kỹ thuật Blender làm theo được ngay

### 4. Mô phỏng vải nhanh (strigoi relic / CGArt, reel 2507735059755490)
1. Shift+A → Mesh → **Cube** (vật bị phủ), rồi Shift+A → Mesh → **Plane** đặt phía trên.
2. Chọn Plane → Tab → chuột phải → **Subdivide** (nhiều lần, hoặc Number of Cuts ~30) để vải có đủ lưới mà rủ xuống.
3. Plane: Properties → **Physics → Cloth** (giữ mặc định: Quality 5, Mass 0.3 kg).
4. Cube: **Physics → Collision**.
5. Nhấn **Space** để phát → vải rơi phủ lên khối.
- Áp dụng: thay Cube bằng nhân vật → khăn choàng, áo choàng (ví dụ ở đầu video).
- Mẹo: thêm Subdivision Surface + Shade Smooth cho vải mịn; tăng Quality nếu vải xuyên qua vật.

### 5. Làm bàn tay low-poly (Kavkaz, reel 2678074899316758)
1. Bắt đầu từ **Cube** làm lòng bàn tay → Loop Cut (Ctrl+R) chia 4 cột cho 4 ngón.
2. Chọn mặt trước từng cột → **E (Extrude)** ra ngón tay, mỗi ngón 3 đốt (Ctrl+R thêm vòng ở khớp).
3. Ngón cái: extrude từ mặt bên, xoay (R) chéo ra ngoài.
4. Xoay/cong ngón cho tự nhiên, kéo đỉnh cho bo tròn.
5. Thêm **Subdivision Surface** → được bàn tay lưới đều, sạch.

### 6. Dựng body nhân vật anime bằng retopology (Kang Iwenk Kurniawan, 2 video)
(reel 2317505442456575 và 2550715738683707)
- Đặt **ảnh model sheet** (trước/bên) làm nền, dùng add-on **RetopoFlow** để vẽ lưới.
- Bắt đầu bằng khối hộp thô (ngực) → tăng dần số cạnh → kéo theo viền ảnh.
- **Topology quan trọng**: vòng cạnh tròn đồng tâm quanh ngực, vai, khớp; lưới chạy theo cơ thể.
- Tay/chân: kéo dài ống trụ (extrude vòng cạnh), ngón tay làm từng ống riêng rồi nối vào bàn tay.
- Dùng Sculpt (Smooth/Grab) để làm mềm hình dáng, rồi quay lại Edit Mode chỉnh đỉnh.
- Video có overlay phím chuột: Middle Mouse = xoay view, Shift+Middle = pan, Alt+Right = chọn loop.

### 7. Luffy Gear 5: box modeling từ model sheet (Isma EM, reel 1164616729383336)
- Đặt 2 ảnh tham chiếu (trước + bên) vuông góc nhau.
- Mặt: bắt đầu từ vài mặt phẳng quanh mắt/miệng, **E** extrude cạnh, **G** di chuyển, **G Z** khoá trục,
  **S** scale, **Ctrl+R** loop cut, **Ctrl+B** bevel → vẽ dần lưới theo ảnh.
- Thân/tay/chân: dựng khối hộp thô rồi chỉnh.
- Tóc mây: làm khối riêng, lưới dày, tạo hình xoắn.

### 8. Rig chân với Corrective Bones + Bendy Bones (Beten_3D / rigging.pro, reel 1131868392575197)
- Khi gập gối mạnh, mesh bị "móp"/mất thể tích ở đùi và bắp chân.
- Giải pháp: thêm **corrective bones** (xương phụ) và bật **Bendy Bones (B-Bones)** cho xương đùi/ống chân
  (Bone Properties → Bendy Bones → Segments > 1).
- Kết quả: đùi và bắp chân "ép" lại tự nhiên, giữ thể tích ở tư thế cực đoan.

### 9. 3D → Anime: 9 bước (Studio Ryubicon, reel 2436017103598724)
1. **Toon shader** (Shader to RGB + Color Ramp kiểu Constant)
2. **Textures** tô phẳng
3. **Outlines** (Solidify với Flip Normals + vật liệu đen, hoặc Line Art / Freestyle)
4. **Rim Light** (đèn viền phía sau)
5. **Fog** (sương mù/Volume, hoặc Mist pass)
6. **Lighting** (ánh sáng hợp bối cảnh)
7. **Render Properties** (chỉnh View Transform về Standard để màu không bị nhạt)
8. **Depth of Field** (camera làm mờ hậu cảnh)
9. **Bloom** (phát sáng: Glare node trong Compositor)

## B. Sculpt (điêu khắc), chủ yếu là timelapse để xem quy trình

### 10. Speedsculpt Ettin, quái 2 đầu (RavenCrow Minis, reel 1818300012567508). **Làm trong Blender**
- Dựng **khối hộp thô** (blockout) cho từng phần → sculpt (Clay Strips, Crease, Draw Sharp) thành cơ bắp, nếp da.
- Phụ kiện (khiên, thắt lưng, sừng): mesh riêng bằng box modeling.
- Mục đích: in 3D miniatures cho DnD/Warhammer.

### 11. Dabi (Laura Mercadal, reel 1627087545406858). **ZBrush + Blender**
- Sculpt trong ZBrush: khối đầu → mặt → tóc nhọn (từng mảng) → chỉ khâu (mảnh nhỏ lặp lại) → cổ áo.
- Render trong Blender: ánh sáng xanh lạnh, rim light, hạt bụi.
- Lời khuyên của tác giả: **lùi lại nhìn tổng thể thường xuyên**, đừng chỉnh quá tay.

### 12. Bust nhân vật hoạt hình (gu cleve 3d, reel 1861593668393108). **ZBrush**
- 3 giờ rút còn 1 phút 20. Đặt **concept 2D ở nền**, chỉnh khối 3D khớp với tranh từ nhiều góc.
- Các phần riêng: mũ, tai, tóc, mắt. Phong cách stylized: mũi dài, cằm to.

### 13. Bust nữ elf (Sergio Velandia / Zbrushtuts, reel 40501100292869719). **ZBrush**
- Chi tiết mắt, môi, mũi kỹ. Tóc làm bằng các dải dài. Polypaint màu da nhẹ.

### 14. Vẽ tóc stylized (Chicken War Studio, reel 873984525153156). **ZBrush, tiếng Việt**
- Dùng cọ **Curve Tube** vẽ lọn tóc → bỏ khớp thừa / thu nhỏ đầu lọn.
- **Move** cho đẹp hình → **Ctrl+D** (nhân đôi, tăng độ chia) → Move chỉnh tiếp → kéo phần đuôi loe ra.
- Tóc làm **từng mảng lớn** trước, rồi chia nhỏ dần.

> 💡 Trong Blender, tương đương Curve Tube của ZBrush: vẽ Bezier Curve + Geometry → Bevel (Depth)
> + Taper. Hoặc dùng brush **Snake Hook** trong Sculpt Mode.

## Gợi ý thứ tự học (từ dễ tới khó)
1. Spin (bình gốm) → 2. Cloth sim → 3. Bàn tay box modeling → 4. Toon shader (3D → Anime)
→ 5. Body anime + retopology → 6. Sculpt (blockout → chi tiết) → 7. Rig + Bendy Bones

---

# Đợt 3

## 15. Sculpt động vật, rồng và texture cho trang sức (Rhino Jfr, reel 1910328216453199)
Video dài 8 phút giới thiệu các ví dụ làm trong **Rhino JFR** (phần mềm CAD trang sức), không phải Blender.
Kỹ thuật thấy được và cách làm tương đương trong Blender:

| Kỹ thuật trong video | Làm trong Blender |
| --- | --- |
| Đầu sư tử, khỉ, rồng: từ khối cầu sculpt dần ra chi tiết | Sculpt Mode: UV Sphere → Remesh → Grab, Clay Strips → Crease cho bờm/vảy |
| Vòng nhẫn phủ hoa văn lưới/kim cương lặp lại từ thư viện texture | Ảnh đen trắng (heightmap) → Subdivision + **Displace** modifier (Texture = ảnh, Coordinates = UV) |
| Dải hoa văn 2D (hoa, lá cuộn) "uốn" quanh vòng nhẫn thành phù điêu | Làm phù điêu trên tấm phẳng → **Curve modifier** hoặc **Simple Deform (Bend 360°)** để quấn quanh vòng |
| Hoa văn cuộn (scroll/filigree) dựng từ đường cong | Bezier Curve vẽ đường xoắn → Bevel có Taper → Convert to Mesh |
| Rải đá/vảy kín bề mặt cong (vòng tròn xanh lấp đầy) | **Geometry Nodes**: Distribute Points on Faces (Poisson Disk) → Instance on Points (viên đá/vảy) → Align to normal |
| Đài sen nhiều cánh | Làm 1 cánh → **Array** với Object Offset là Empty xoay (360°/số cánh) = mảng hình tròn |
| Vân vỏ cây, vảy rồng phủ lên khối | Sculpt brush có **Texture** (Stroke: Area Plane / Anchored), hoặc Displace bằng ảnh |
| Xuất mô hình để đúc/in 3D | Kiểm tra mesh kín (3D Print Toolbox: Non-manifold, Thickness) → xuất STL |

## 16. Bust nữ đeo mặt nạ, tóc bob (Sergio Velandia / Zbrushtuts, reel 1146009928397792). **ZBrush**
Video timelapse 35 giây. Nhân vật rất gần Checkmate: tóc bob có mái bằng, mắt kẻ đậm, lông mi dày, môi mảnh, hình xăm ở vai.

| Kỹ thuật trong video | Làm trong Blender |
| --- | --- |
| Mái tóc là **các mảng khối dày tách rời** (như những tấm phẳng), có khe hở giữa các mảng; phần dài phía sau cũng là các mảng lớn | Mỗi mảng là một khối riêng: Cube → Subdivision → Grab/Move cho cong theo đầu. Giữ khe giữa các mảng để tạo bóng đổ rõ. Chỉ chia nhỏ sau khi khối lớn đã đẹp |
| **Lông mi là hình khối riêng**, nhọn, dày, xếp quanh mí như răng cưa | Làm 1 sợi lông mi (cone dẹt, cong) → Array + Curve modifier chạy theo đường mí. Hoặc Geometry Nodes: Instance on Points dọc cạnh mí |
| Mí mắt, viền kẻ mắt, môi: tách bằng **Polygroups/mask**, sculpt nét sắc bằng Dam Standard | Sculpt: **Draw Sharp / Crease** cho đường mí. Face Sets (Ctrl+W) để tách vùng rồi Mask theo Face Set |
| **Tô màu thẳng lên mesh** (Polypaint): da, má hồng, son, phấn mắt | **Vertex Paint** hoặc **Texture Paint** (cần UV) với màu phẳng, mềm |
| Mặt nạ: khối riêng ôm mặt, cạnh vát, có gai và hoa văn xoắn nổi | Duplicate vùng mặt (Shift+D vùng đã chọn → P Separate) → Solidify → sculpt hoa văn. Gai = cone dẹt |
| Hình xăm trên vai: hình 2D có màu dán lên da | Ảnh PNG nền trong suốt → Texture Paint với Stencil, hoặc trộn ảnh vào vật liệu da bằng Mix + Alpha (UV Project) |
| Xem lại tổng thể từ nhiều góc, so với ảnh concept ở góc màn hình | Mở thêm cửa sổ Image Editor để hiện concept bên cạnh viewport |
