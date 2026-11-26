// osascript -l JavaScript snap.js left|right  -> front window to left 2/3 or right 1/3 of its screen
ObjC.import('AppKit');
function run(argv) {
  const side = argv[0];
  const se = Application('System Events');
  const proc = se.processes.whose({frontmost: true})[0];
  const win = proc.windows[0];
  const scr = $.NSScreen.mainScreen;            // screen with the focused window
  const full = $.NSScreen.screens.objectAtIndex(0).frame; // primary, for y flip
  const v = scr.visibleFrame;
  const top = full.size.height - (v.origin.y + v.size.height);
  const left = v.origin.x, W = v.size.width, H = v.size.height;
  const split = Math.round(W * 2 / 3);
  if (side === 'left') { win.position = [left, top]; win.size = [split - 1, H]; }
  else { win.position = [left + split, top]; win.size = [W - split, H]; }
}
