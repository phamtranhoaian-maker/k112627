/* Kết nối Supabase cho đăng nhập bằng mã PIN.
   Lấy ở Supabase: Project Settings → API (hoặc Data API / API Keys)
   - url:     Project URL, dạng https://xxxxxxxx.supabase.co
   - anonKey: khoá "anon public" (hoặc "publishable"). KHÔNG dán khoá service_role / secret vào đây.
   Để trống cả hai thì website chạy như cũ, không cần mã PIN. */
window.E11_SUPABASE = {
  url: "https://nejbzcbjuiuizxutcogr.supabase.co",
  anonKey: "sb_publishable_WmwOANuHLvyhz0F_9Y_ZKA_DAPXfNUF",
  site: "e11"   /* nhãn web lớp 11 – project này dùng chung với web lớp 10 ("e10") */
};
