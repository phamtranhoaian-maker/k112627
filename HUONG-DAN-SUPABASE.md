# Hướng dẫn bật đăng nhập mã PIN (Supabase)

1. **Chạy SQL** (chạy lại khi file này được cập nhật; không mất dữ liệu): Supabase → SQL Editor → New query → dán toàn bộ `supabase-setup.sql` → Run.
2. **Tạo tài khoản admin:** Authentication → Users → Add user → Create new user (email + mật khẩu, tích *Auto Confirm User*).
   Sau đó chạy trong SQL Editor (thay email):
   ```sql
   insert into public.admins(user_id, email)
     select id, email from auth.users where email = 'EMAIL_CUA_CO@gmail.com'
     on conflict do nothing;
   ```
3. **Tắt đăng ký tự do (khuyên dùng):** Authentication → Sign In / Providers → tắt *Allow new users to sign up*.
4. **Điền kết nối:** sửa `supabase-config.js`, điền `url` (Project URL) và `anonKey` (khoá *anon public* / *publishable*).
   Tuyệt đối không dán khoá *service_role* / *secret*.
5. **Dùng:**
   - Trang học sinh: `https://<địa-chỉ-web>/` → nhập **tên đăng nhập** + **mã PIN 6 số**.
     Tên đăng nhập tự tạo từ họ tên (Nguyễn Văn An → `nguyenvanan`); học sinh gõ họ tên có dấu cũng được.
   - Trang quản trị: `https://<địa-chỉ-web>/admin.html` → đăng nhập email + mật khẩu admin.

Để trống `supabase-config.js` thì website chạy như cũ, không cần mã PIN.

Ghi chú:
- Mã PIN dùng để nhận diện học sinh và lưu điểm; tài liệu (PDF, audio, đề) vẫn là file công khai trên website.
- Chống dò mã: sai 10 lần với cùng một tên đăng nhập, hoặc 30 lần từ cùng một mạng, trong 10 phút thì bị chặn tạm 10 phút.
- Đổi PIN hoặc khoá một học sinh: em đó bị đăng xuất ở mọi máy, điểm vẫn giữ nguyên.
