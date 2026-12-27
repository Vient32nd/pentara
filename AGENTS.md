# PENTARA: Arena of Five Seals
Game 3D đối kháng 1v1 góc nhìn thứ nhất. Trang chạy thật: https://pentara-arena.vercel.app. Trả lời chủ dự án bằng tiếng Việt, ngắn gọn.

## Bí mật, đọc trước
- Không in, không ghi vào kho, không gửi vào khung chat: mật khẩu, token, khóa payOS/SePay, chuỗi kết nối Neon, biến môi trường, `auth.json`.
- Không giải mã hay kéo biến môi trường của Vercel về. Đổi giá trị thì chủ dự án tự nhập trên trang Vercel.
- Không xóa Blob `pentara-data` (khóa ký đăng nhập phụ thuộc nó). Không đụng dự án Vercel hay Neon khác.
- Chỉ dùng gói miễn phí. Không mua gì.
- Chỉ chạy cục bộ. Không tạo cloud task, không lưu ghi nhớ lên tài khoản.

## Bố cục (mọi đường dẫn cố định ở /home/claude, chạy trong WSL Ubuntu)
- `game3/src/*.js`: mã game, ghép theo thứ tự trong `game3/build.sh`. `80_ui.js` giao diện, `77_shop.js` cửa hàng, `70_game.js` trận đấu, `75b_live.js` quản trị, `72_explore.js` khám phá, `59*_new.js` bộ chiêu, `33b_d12.js` dáng.
- `game3/src/00_head.html` là tệp SINH RA. Sửa HTML ở `bk/00_head.v2.html`, CSS ở `forge/glass/aov.css`.
- `game3/art` ảnh thẻ, biểu tượng; `forge/hero` mô hình đã xuất; `forge/heroes/q*.py` mã dựng tướng (cần bpy).
- `cards/` chụp thẻ (`cfg.mjs` dáng và góc máy, `splash.py` khung hình, `bgx.py` nền riêng). `ui/` vẽ biểu tượng chiêu.
- `pentara/` là kho nhánh main đang chạy thật: `api/`, `lib/` là backend; `public/` là tệp SINH RA, đừng sửa tay.
- `win/app/main.go` là app Windows, tải thẳng trang web nên sửa web thì exe tự có. Chỉ dựng lại khi sửa main.go.

## Quy trình mỗi lần sửa
1. `bash /home/claude/setup.sh; . /home/claude/venv/bin/activate`
2. Sửa mã trong `game3/src` (hoặc `pentara/api`, `pentara/lib`).
3. `cd /home/claude/forge/glass && python3 restyle.py && cd /home/claude/game3 && bash build.sh`
4. `cd /tmp/t && npx eslint bundle.mjs | grep -i "no-undef\|parsing"` phải trống.
5. Thử tại chỗ: `node /home/claude/web/dev.mjs 4188` rồi mở http://localhost:4188 (dừng sau khi thử).
6. `bash /home/claude/web/push.sh "nội dung sửa"`: đóng gói và đẩy nhánh main.
7. Đưa lên trang: tạo deployment production từ GitHub (không tải thư mục lên). Dùng Vercel CLI đã đăng nhập sẵn trong máy, không cần plugin; `npx vercel whoami` để kiểm tra:
   `printf '{"name":"pentara","project":"prj_nLyO9iOeSkUSsfIQlRVRsatAfLxP","target":"production","gitSource":{"type":"github","repoId":1511174559,"ref":"main"}}' > /tmp/d.json && npx vercel api "/v13/deployments?teamId=team_6KB5K4BjHwqIv83mxXTNnRsz&skipAutoDetectionConfirmation=1" -X POST --input /tmp/d.json`
   Nếu chưa đăng nhập thì báo chủ dự án tự chạy `npx vercel login`; có công cụ Vercel MCP thì dùng cũng được.
8. Sau 2 phút, `https://pentara-arena.vercel.app/ver.json` phải khớp `pentara/public/ver.json`.
9. Lưu mã nguồn: `cd /home/claude && git add -A && git commit -m "..." && git push origin source`.

App Windows: `cd /home/claude/win/app && GOOS=windows GOARCH=amd64 go build -ldflags "-H windowsgui -s -w" -o ../Pentara.exe .` rồi làm bước 6 đến 8.

Bản dự phòng: chủ dự án nhắn đúng một chữ "backup" thì khôi phục nhánh main về commit `9b67be7556688e9352a01240b2c6e3e1d70efd75` (tạo commit mới, không force push).

## Gu của chủ dự án
- Sắc sảo, người lớn, đẹp như MOBA; mặt anime, không giả người thật; không đổi khuôn mặt tướng cũ; không khối thô, không trẻ con.
- Tên tướng tiếng Anh. Giao diện tối, tinh tế, sang, không hầm hồ; không trang trí lá, lông, gai. Bố cục thẳng hàng.
- Thẻ: tướng phóng to, dáng riêng theo tính cách, nền thiết kế riêng, kiểu tóc đa dạng. Tướng nam dáng vững.
- Không hồi máu, trừ chiêu EX của Vermilia, Astoria, Phaedra. Web bắt buộc đăng nhập. Giữ xu ngôi sao.
- Sảnh đang được thích: không đổi ngoài phần được yêu cầu. Không dùng nhân vật hay logo có bản quyền.
- Làm nhanh, ít hỏi, sửa tới đâu đưa lên tới đó.
