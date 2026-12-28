# PENTARA: Arena of Five Seals
Game 3D đối kháng 1v1 góc nhìn thứ nhất. Trang chạy thật: https://pentara-arena.vercel.app. Trả lời chủ dự án bằng tiếng Việt, ngắn gọn.

## Bí mật, đọc trước
- Không in, không ghi vào kho, không gửi vào khung chat: mật khẩu, token, khóa payOS/SePay, chuỗi kết nối Neon, biến môi trường, `auth.json`.
- Không giải mã hay kéo biến môi trường của Vercel về. Đổi giá trị thì chủ dự án tự nhập trên trang Vercel.
- Không xóa Blob `pentara-data` (khóa ký đăng nhập phụ thuộc nó). Không đụng dự án Vercel hay Neon khác.
- Chỉ dùng gói miễn phí. Không mua gì.
- Chỉ chạy cục bộ. Không tạo cloud task, không lưu ghi nhớ lên tài khoản.

## Môi trường
- Chủ dự án dùng Windows, KHÔNG dùng WSL hay Ubuntu. Chạy thẳng bằng PowerShell trong thư mục chứa tệp này.
- Mọi việc dựng, kiểm lỗi, push, deploy đều qua `python pt.py ...`. Nó tự đổi đường dẫn `/home/claude`, `/tmp/t` ghi trong các script sang thư mục này, nên đừng sửa các đường dẫn đó và đừng chạy thẳng `build.sh`, `push.sh`, `setup.sh`, `web/deploy.py`.
- Ghi tệp bằng UTF-8, xuống dòng LF.

## Bố cục (đường dẫn tính từ thư mục này)
- `game3/src/*.js`: mã game, ghép theo thứ tự trong `game3/build.sh`. `80_ui.js` giao diện, `77_shop.js` cửa hàng, `70_game.js` trận đấu, `75b_live.js` quản trị, `72_explore.js` khám phá, `59*_new.js` bộ chiêu, `33b_d12.js` dáng.
- `game3/src/00_head.html` là tệp SINH RA. Sửa HTML ở `bk/00_head.v2.html`, CSS ở `forge/glass/aov.css`.
- `game3/art` ảnh thẻ, biểu tượng; `forge/hero` mô hình đã xuất; `forge/heroes/q*.py` mã dựng tướng (Blender dạng thư viện).
- `cards/` chụp thẻ (`cfg.mjs` dáng và góc máy, `splash.py` khung hình, `bgx.py` nền riêng). `ui/` vẽ biểu tượng chiêu.
- `pentara/` là kho nhánh main đang chạy thật: `api/`, `lib/` là backend; `public/` là tệp SINH RA, đừng sửa tay.
- `win/app/main.go` là app Windows, tải thẳng trang web nên sửa web thì exe tự có. Chỉ dựng lại khi sửa main.go.

## Dựng tướng mới
Đọc `TUONG.md` và làm đúng thứ tự trong đó. Phải tự mở ảnh xem thử ở mỗi bước, chưa đẹp thì làm lại.

## Quy trình mỗi lần sửa
1. `git pull --ff-only origin source` và `git -C pentara pull --ff-only origin main`.
2. Sửa mã trong `game3/src` (hoặc `pentara/api`, `pentara/lib`). Thêm tệp mã mới thì thêm tên vào danh sách trong `game3/build.sh`.
3. `python pt.py build` rồi `python pt.py check`, phải báo "không có lỗi".
4. Thử tại chỗ: `python pt.py serve 4188`, mở http://localhost:4188, dừng sau khi thử.
5. `python pt.py push "nội dung sửa"`: đóng gói và push nhánh main.
6. `python pt.py deploy`: đưa lên Vercel bằng CLI đã đăng nhập, đợi web nhận bản mới. Báo chưa đăng nhập thì chủ dự án tự chạy `npx vercel login`.
7. Lưu mã nguồn: `git add -A`, `git commit -m "..."`, `git push origin source`.

App Windows (cần Go): trong `win/app` chạy `go build -ldflags "-H windowsgui -s -w" -o ../Pentara.exe .` rồi làm bước 5 đến 7.

Bản dự phòng: chủ dự án nhắn đúng một chữ "backup" thì khôi phục nhánh main về commit `9b67be7556688e9352a01240b2c6e3e1d70efd75` (tạo commit mới, không force push).

## Gu của chủ dự án
- Sắc sảo, người lớn, đẹp như MOBA; mặt anime, không giả người thật; không đổi khuôn mặt tướng cũ; không khối thô, không trẻ con.
- Tên tướng tiếng Anh. Giao diện tối, tinh tế, sang, không hầm hồ; không trang trí lá, lông, gai. Bố cục thẳng hàng.
- Thẻ: tướng phóng to, dáng riêng theo tính cách, nền thiết kế riêng, kiểu tóc đa dạng. Tướng nam dáng vững.
- Không hồi máu, trừ chiêu EX của Vermilia, Astoria, Phaedra. Web bắt buộc đăng nhập. Giữ xu ngôi sao.
- Sảnh đang được thích: không đổi ngoài phần được yêu cầu. Không dùng nhân vật hay logo có bản quyền.
- Làm nhanh, ít hỏi, sửa tới đâu đưa lên tới đó.

## Giá và cân bằng
- `lib/price.js` (máy chủ) và bảng `BL2`, `PIX`, `PRG` trong `60_chars.js` sinh ra từ cùng một chỗ: `web/bal/mkbal.py` rồi `web/balput.py`. Đừng sửa tay một bên.
- 1 gem = 100đ = 4 bụi ấn = 12 vàng. Tối thượng 4.000 đến 5.000 gem, Siêu tối thượng 8.500 đến 16.500 gem.
- Quầy tướng, mã quà, hỗ trợ, tướng chơi thử: `77b_more.js`, `lib/code.js`, `lib/sup.js`. Kiểm bằng `web/ecotest2.mjs`.
