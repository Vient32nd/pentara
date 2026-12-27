//go:build windows

package edge

import "unsafe"

// Success cho biết lần tải trang vừa rồi có xong không.
func (i *ICoreWebView2NavigationCompletedEventArgs) Success() bool {
	var ok int32
	i.vtbl.GetIsSuccess.Call(uintptr(unsafe.Pointer(i)), uintptr(unsafe.Pointer(&ok)))
	return ok != 0
}

// Status trả về mã lỗi mạng của lần tải trang.
func (i *ICoreWebView2NavigationCompletedEventArgs) Status() uint32 {
	var s uint32
	i.vtbl.GetWebErrorStatus.Call(uintptr(unsafe.Pointer(i)), uintptr(unsafe.Pointer(&s)))
	return s
}
