//go:build windows

// Pentara cho Windows: cửa sổ riêng chạy thẳng trò chơi trên trang chính thức.
// Nội dung luôn lấy từ trang nên trang cập nhật lúc nào thì ứng dụng có bản mới lúc đó.
package main

import (
	"encoding/json"
	"os"
	"path/filepath"
	"runtime"
	"strings"
	"syscall"
	"unsafe"

	"github.com/wailsapp/go-webview2/pkg/edge"
	"github.com/wailsapp/go-webview2/webviewloader"
	"golang.org/x/sys/windows"
)

const (
	version  = "1.1"
	home     = "https://pentara-arena.vercel.app/"
	title    = "Pentara"
	wv2Page  = "https://go.microsoft.com/fwlink/p/?LinkId=2124703"
	mutexNm  = "PentaraArenaWindow"
	clsName  = "PentaraWnd"
	bgR, bgG = 4, 8
	bgB      = 15
)

var (
	u32 = windows.NewLazySystemDLL("user32.dll")
	g32 = windows.NewLazySystemDLL("gdi32.dll")
	k32 = windows.NewLazySystemDLL("kernel32.dll")
	s32 = windows.NewLazySystemDLL("shell32.dll")
	dwm = windows.NewLazySystemDLL("dwmapi.dll")

	pRegisterClassEx  = u32.NewProc("RegisterClassExW")
	pCreateWindowEx   = u32.NewProc("CreateWindowExW")
	pDefWindowProc    = u32.NewProc("DefWindowProcW")
	pShowWindow       = u32.NewProc("ShowWindow")
	pUpdateWindow     = u32.NewProc("UpdateWindow")
	pGetMessage       = u32.NewProc("GetMessageW")
	pTranslateMessage = u32.NewProc("TranslateMessage")
	pDispatchMessage  = u32.NewProc("DispatchMessageW")
	pPostQuitMessage  = u32.NewProc("PostQuitMessage")
	pDestroyWindow    = u32.NewProc("DestroyWindow")
	pPostMessage      = u32.NewProc("PostMessageW")
	pLoadIcon         = u32.NewProc("LoadIconW")
	pLoadCursor       = u32.NewProc("LoadCursorW")
	pMessageBox       = u32.NewProc("MessageBoxW")
	pGetWindowLong    = u32.NewProc("GetWindowLongPtrW")
	pSetWindowLong    = u32.NewProc("SetWindowLongPtrW")
	pSetWindowPos     = u32.NewProc("SetWindowPos")
	pGetPlacement     = u32.NewProc("GetWindowPlacement")
	pSetPlacement     = u32.NewProc("SetWindowPlacement")
	pMonitorFromWnd   = u32.NewProc("MonitorFromWindow")
	pGetMonitorInfo   = u32.NewProc("GetMonitorInfoW")
	pGetSysMetrics    = u32.NewProc("GetSystemMetrics")
	pFindWindow       = u32.NewProc("FindWindowW")
	pSetForeground    = u32.NewProc("SetForegroundWindow")
	pIsIconic         = u32.NewProc("IsIconic")
	pGetKeyState      = u32.NewProc("GetKeyState")
	pGetDpiForWindow  = u32.NewProc("GetDpiForWindow")
	pSolidBrush       = g32.NewProc("CreateSolidBrush")
	pGetModuleHandle  = k32.NewProc("GetModuleHandleW")
	pSetExecState     = k32.NewProc("SetThreadExecutionState")
	pShellExecute     = s32.NewProc("ShellExecuteW")
	pSetAppID         = s32.NewProc("SetCurrentProcessExplicitAppUserModelID")
	pDwmAttr          = dwm.NewProc("DwmSetWindowAttribute")
)

type wndClassEx struct {
	size, style               uint32
	proc                      uintptr
	clsExtra, wndExtra        int32
	inst, icon, cursor, brush uintptr
	menu, class               *uint16
	iconSm                    uintptr
}
type rect struct{ l, t, r, b int32 }
type point struct{ x, y int32 }
type msg struct {
	hwnd    uintptr
	message uint32
	w, l    uintptr
	time    uint32
	pt      point
	priv    uint32
}
type placement struct {
	size, flags, show uint32
	min, max          point
	normal            rect
}
type monInfo struct {
	size      uint32
	mon, work rect
	flags     uint32
}
type minMax struct{ reserved, maxSize, maxPos, minTrack, maxTrack point }

// trạng thái cửa sổ lần chơi trước
type state struct {
	Full bool `json:"full"`
	Max  bool `json:"max"`
}

var (
	hwnd    uintptr
	web     *edge.Chromium
	ready   bool
	full    bool
	before  placement
	style   uintptr
	st      = state{Max: true}
	dataDir string
	failed  bool
)

func w(s string) *uint16   { p, _ := windows.UTF16PtrFromString(s); return p }
func up(p *uint16) uintptr { return uintptr(unsafe.Pointer(p)) }

func box(text string, flags uintptr) int {
	r, _, _ := pMessageBox.Call(hwnd, up(w(text)), up(w(title)), flags)
	return int(r)
}

// mở địa chỉ https bằng trình duyệt mặc định của máy
func openOut(u string) {
	if strings.HasPrefix(u, "https://") {
		pShellExecute.Call(0, up(w("open")), up(w(u)), 0, 0, 1)
	}
}

func loadState() {
	if b, e := os.ReadFile(filepath.Join(dataDir, "window.json")); e == nil {
		_ = json.Unmarshal(b, &st)
	}
}
func saveState() {
	if b, e := json.Marshal(st); e == nil {
		_ = os.WriteFile(filepath.Join(dataDir, "window.json"), b, 0o644)
	}
}

const gwlStyle = ^uintptr(15) // -16

func setFull(on bool) {
	if on == full {
		return
	}
	full = on
	if on {
		before.size = uint32(unsafe.Sizeof(before))
		pGetPlacement.Call(hwnd, uintptr(unsafe.Pointer(&before)))
		style, _, _ = pGetWindowLong.Call(hwnd, gwlStyle)
		mon, _, _ := pMonitorFromWnd.Call(hwnd, 2)
		mi := monInfo{}
		mi.size = uint32(unsafe.Sizeof(mi))
		pGetMonitorInfo.Call(mon, uintptr(unsafe.Pointer(&mi)))
		pSetWindowLong.Call(hwnd, gwlStyle, style&^uintptr(0x00CF0000))
		pSetWindowPos.Call(hwnd, 0, uintptr(mi.mon.l), uintptr(mi.mon.t), uintptr(mi.mon.r-mi.mon.l), uintptr(mi.mon.b-mi.mon.t), 0x0020|0x0200)
	} else {
		pSetWindowLong.Call(hwnd, gwlStyle, style)
		pSetPlacement.Call(hwnd, uintptr(unsafe.Pointer(&before)))
		pSetWindowPos.Call(hwnd, 0, 0, 0, 0, 0, 0x0001|0x0002|0x0004|0x0020|0x0200)
	}
	st.Full = on
	saveState()
	if ready {
		web.Resize()
		web.Eval("window.dispatchEvent(new CustomEvent('pentara-full',{detail:" + map[bool]string{true: "1", false: "0"}[on] + "}))")
	}
}

func keyDown(vk uintptr) bool { r, _, _ := pGetKeyState.Call(vk); return r&0x8000 != 0 }

// F11 hoặc Alt+Enter đổi toàn màn hình, F5 tải lại
func accel(vk uint) bool {
	switch {
	case vk == 0x7A, vk == 0x0D && keyDown(0x12):
		pPostMessage.Call(hwnd, wmFull, 0, 0)
		return true
	case vk == 0x74:
		web.Navigate(home)
		return true
	}
	return false
}

const wmFull = 0x8000 + 1

var asleep bool

func wndProc(h uintptr, m uint32, wp, lp uintptr) uintptr {
	switch m {
	case wmFull:
		setFull(!full)
		return 0
	case 0x0005: // WM_SIZE
		if ready {
			if wp == 1 { // thu nhỏ: ngừng vẽ, trả máy cho việc khác
				if !asleep {
					asleep = true
					_ = web.Hide()
					pSetExecState.Call(0x80000000)
				}
				return 0
			}
			if asleep {
				asleep = false
				_ = web.Show()
				pSetExecState.Call(0x80000000 | 0x00000002 | 0x00000001)
			}
			web.Resize()
		}
		if !full && (wp == 0 || wp == 2) && ready {
			st.Max = wp == 2
		}
		return 0
	case 0x0003: // WM_MOVE
		if ready {
			_ = web.NotifyParentWindowPositionChanged()
		}
		return 0
	case 0x0007, 0x0006: // WM_SETFOCUS, WM_ACTIVATE
		if ready && (m == 7 || wp&0xffff != 0) {
			web.Focus()
		}
	case 0x0024: // WM_GETMINMAXINFO
		mm := (*minMax)(ptr(lp))
		mm.minTrack = point{960, 580}
		return 0
	case 0x02E0: // WM_DPICHANGED
		r := (*rect)(ptr(lp))
		if !full {
			pSetWindowPos.Call(h, 0, uintptr(r.l), uintptr(r.t), uintptr(r.r-r.l), uintptr(r.b-r.t), 0x0004|0x0010)
		}
		return 0
	case 0x0010: // WM_CLOSE
		saveState()
		if !ready { // đóng khi còn đang mở: thoát thẳng cho gọn
			os.Exit(0)
		}
		ready = false
		web.ShuttingDown()
		pDestroyWindow.Call(h)
		return 0
	case 0x0002: // WM_DESTROY
		pPostQuitMessage.Call(0)
		return 0
	}
	r, _, _ := pDefWindowProc.Call(h, uintptr(m), wp, lp)
	return r
}

//go:nocheckptr
func ptr(p uintptr) unsafe.Pointer { return *(*unsafe.Pointer)(unsafe.Pointer(&p)) }

const offline = `<!doctype html><meta charset=utf-8><title>Pentara</title><style>html,body{height:100%;margin:0}body{display:grid;place-content:center;justify-items:center;gap:18px;background:#04080f;color:#ece5d5;font:17px/1.6 "Segoe UI",sans-serif;text-align:center}h1{margin:0;font:600 34px/1.2 "Palatino Linotype",serif;color:#f0dfb6}button{padding:14px 34px;border:1px solid #c9a866;background:#c9a866;color:#1a1206;font:600 17px "Segoe UI";cursor:pointer}</style><h1>Không kết nối được</h1><p>Pentara cần mạng để tải trò chơi. Kiểm tra mạng rồi thử lại.</p><button onclick="chrome.webview.postMessage('retry')">Thử lại</button><script>addEventListener('online',()=>chrome.webview.postMessage('retry'))</script>`

func main() {
	runtime.LockOSThread()
	defer func() {
		if e := recover(); e != nil {
			box("Pentara gặp lỗi và phải đóng lại. Mở lại lần nữa, nếu vẫn lỗi hãy khởi động lại máy.", 0x10)
			os.Exit(1)
		}
	}()
	base := os.Getenv("LOCALAPPDATA")
	if base == "" {
		base = os.TempDir()
	}
	dataDir = filepath.Join(base, "Pentara")
	_ = os.MkdirAll(dataDir, 0o755)
	loadState()
	pSetAppID.Call(up(w("Pentara.Arena")))

	// chỉ mở một cửa sổ; mở lần hai thì đưa cửa sổ cũ lên trước
	if _, e := windows.CreateMutex(nil, false, w(mutexNm)); e == windows.ERROR_ALREADY_EXISTS {
		if h, _, _ := pFindWindow.Call(up(w(clsName)), 0); h != 0 {
			if i, _, _ := pIsIconic.Call(h); i != 0 {
				pShowWindow.Call(h, 9)
			}
			pSetForeground.Call(h)
			return
		}
	}

	if v, e := webviewloader.GetAvailableCoreWebView2BrowserVersionString(""); e != nil || v == "" {
		if box("Máy này chưa có WebView2, thành phần miễn phí của Microsoft mà Pentara cần để chạy.\n\nBấm OK để tải từ trang của Microsoft. Cài xong thì mở lại Pentara.", 0x1|0x40) == 1 {
			openOut(wv2Page)
		}
		return
	}

	inst, _, _ := pGetModuleHandle.Call(0)
	icon, _, _ := pLoadIcon.Call(inst, 1)
	cur, _, _ := pLoadCursor.Call(0, 32512)
	brush, _, _ := pSolidBrush.Call(uintptr(bgR | bgG<<8 | bgB<<16))
	wc := wndClassEx{style: 3, proc: syscall.NewCallback(wndProc), inst: inst, icon: icon, iconSm: icon, cursor: cur, brush: brush, class: w(clsName)}
	wc.size = uint32(unsafe.Sizeof(wc))
	if r, _, e := pRegisterClassEx.Call(uintptr(unsafe.Pointer(&wc))); r == 0 {
		box("Không mở được cửa sổ: "+e.Error(), 0x10)
		return
	}
	sw, _, _ := pGetSysMetrics.Call(0)
	sh, _, _ := pGetSysMetrics.Call(1)
	ww, wh := sw*4/5, sh*4/5
	h, _, e := pCreateWindowEx.Call(0, up(w(clsName)), up(w(title)), 0x00CF0000|0x02000000, (sw-ww)/2, (sh-wh)/2, ww, wh, 0, 0, inst, 0)
	if h == 0 {
		box("Không mở được cửa sổ: "+e.Error(), 0x10)
		return
	}
	hwnd = h
	dark := uint32(1)
	pDwmAttr.Call(h, 20, uintptr(unsafe.Pointer(&dark)), 4)
	capt := uint32(bgR | bgG<<8 | bgB<<16)
	pDwmAttr.Call(h, 35, uintptr(unsafe.Pointer(&capt)), 4)
	show := uintptr(1)
	if st.Max || st.Full {
		show = 3
	}
	pShowWindow.Call(h, show)
	pUpdateWindow.Call(h)

	web = edge.NewChromium()
	web.DataPath = filepath.Join(dataDir, "WebView2")
	web.SetErrorCallback(func(e error) {
		// chưa mở xong mà hỏng ở bước khởi tạo thì báo rõ rồi thoát, đừng để cửa sổ trống
		if t := e.Error(); !ready && (strings.Contains(t, "WebView2 environment") || strings.Contains(t, "Webview2Loader") || strings.Contains(t, "creating controller")) {
			box("Không khởi động được WebView2.\n\n"+t+"\n\nKhởi động lại máy, hoặc cài lại WebView2 từ trang của Microsoft rồi thử lần nữa.", 0x10)
			os.Exit(1)
		}
	})
	web.AdditionalBrowserArgs = []string{
		"--force_high_performance_gpu", "--enable-gpu-rasterization", "--enable-zero-copy",
		"--autoplay-policy=no-user-gesture-required", "--disk-cache-size=2147483647",
	}
	web.MessageCallback = func(m string, _ *edge.ICoreWebView2, _ *edge.ICoreWebView2WebMessageReceivedEventArgs) {
		switch {
		case m == "retry":
			web.Navigate(home)
		case m == "full":
			pPostMessage.Call(hwnd, wmFull, 0, 0)
		case m == "quit":
			pPostMessage.Call(hwnd, 0x0010, 0, 0)
		case strings.HasPrefix(m, "open:"):
			openOut(m[5:])
		}
	}
	web.AcceleratorKeyCallback = accel
	web.NavigationCompletedCallback = func(_ *edge.ICoreWebView2, a *edge.ICoreWebView2NavigationCompletedEventArgs) {
		if a.Success() {
			failed = false
		} else if !failed && a.Status() != 14 { // 14: bị thay bằng lần chuyển trang khác
			failed = true
			web.NavigateToString(offline)
		}
	}
	web.ProcessFailedCallback = func(_ *edge.ICoreWebView2, a *edge.ICoreWebView2ProcessFailedEventArgs) {
		k, _ := a.GetProcessFailedKind()
		if k == edge.COREWEBVIEW2_PROCESS_FAILED_KIND_BROWSER_PROCESS_EXITED {
			box("Phần hiển thị vừa dừng đột ngột. Mở lại Pentara để chơi tiếp, dữ liệu của bạn vẫn còn.", 0x30)
			pPostMessage.Call(hwnd, 0x0010, 0, 0)
		} else if k == edge.COREWEBVIEW2_PROCESS_FAILED_KIND_RENDER_PROCESS_EXITED {
			web.Navigate(home)
		}
	}
	if !web.Embed(h) || web.GetController() == nil {
		box("Không khởi động được WebView2. Khởi động lại máy rồi thử lần nữa.", 0x10)
		return
	}
	web.SetBackgroundColour(bgR, bgG, bgB, 255)
	if s, e := web.GetSettings(); e == nil {
		_ = s.PutAreDevToolsEnabled(false)
		_ = s.PutAreDefaultContextMenusEnabled(false)
		_ = s.PutIsStatusBarEnabled(false)
		_ = s.PutIsZoomControlEnabled(false)
		_ = s.PutIsBuiltInErrorPageEnabled(false)
		if s2 := s.GetICoreWebView2Settings2(); s2 != nil {
			if ua, e := s2.GetUserAgent(); e == nil {
				_ = s2.PutUserAgent(ua + " PentaraApp/" + version)
			}
		}
		if s3 := s.GetICoreWebView2Settings3(); s3 != nil {
			_ = s3.PutAreBrowserAcceleratorKeysEnabled(false)
		}
		if s5 := s.GetICoreWebView2Settings5(); s5 != nil {
			_ = s5.PutIsPinchZoomEnabled(false)
		}
		if s6 := s.GetICoreWebView2Settings6(); s6 != nil {
			_ = s6.PutIsSwipeNavigationEnabled(false)
		}
	}
	ready = true
	web.Resize()
	_ = web.Show()
	if st.Full {
		setFull(true)
	}
	web.Navigate(home)
	web.Focus()
	pSetExecState.Call(0x80000000 | 0x00000002 | 0x00000001) // không tắt màn hình khi đang chơi

	var m msg
	for {
		r, _, _ := pGetMessage.Call(uintptr(unsafe.Pointer(&m)), 0, 0, 0)
		if int32(r) <= 0 {
			break
		}
		pTranslateMessage.Call(uintptr(unsafe.Pointer(&m)))
		pDispatchMessage.Call(uintptr(unsafe.Pointer(&m)))
	}
	os.Exit(0) // tắt là tắt hẳn, không để tiến trình nào nằm lại
}
