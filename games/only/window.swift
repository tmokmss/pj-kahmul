import Cocoa
let pid=Int32(CommandLine.arguments[1])!
let windows=CGWindowListCopyWindowInfo(.optionOnScreenOnly,kCGNullWindowID) as! [[String:Any]]
for win in windows where (win[kCGWindowOwnerPID as String] as? Int32)==pid && (win[kCGWindowLayer as String] as? Int)==0 {
    print(win[kCGWindowNumber as String]!)
    exit(0)
}
exit(1)
