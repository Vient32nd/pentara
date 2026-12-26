// Tài khoản quản trị. Chỉ giữ bản băm scrypt, không giữ mật khẩu. Đổi mật khẩu trong Cài đặt thì bản băm này hết tác dụng.
import { idOf } from './core.js';
export const ADMIN = { n: 'admin', id: idOf('admin'), p: 's1$BhKjdlkVOHxWLkdC-GTS4g$h5sinPjOYKCGr1Q3vHgwEB1bCvaWiPxXNUBQeCrj0oU' };
export const isAdmin = (o, u) => o.i === ADMIN.id && !!u.a;
