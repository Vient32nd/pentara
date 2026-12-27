module pentara

go 1.26.0

require (
	github.com/wailsapp/go-webview2 v1.0.0
	golang.org/x/sys v0.27.0
)

require github.com/jchv/go-winloader v0.0.0-20210711035445-715c2860da7e // indirect

replace github.com/wailsapp/go-webview2 => ../dl/go-webview2

replace golang.org/x/sys => ../dl/sys

replace github.com/jchv/go-winloader => ../dl/go-winloader
