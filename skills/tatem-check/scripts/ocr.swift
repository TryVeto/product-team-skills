// OCR a screenshot with Apple's Vision framework and print JSON lines:
// {"text": "...", "x": left, "y": top, "w": width, "h": height, "conf": 0.99} in image pixels, origin top-left.
// Usage: swift ocr.swift image.png  (or compile: swiftc -O ocr.swift -o ocr)
import Foundation
import Vision
import AppKit

let args = CommandLine.arguments
guard args.count > 1, let img = NSImage(contentsOfFile: args[1]),
      let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
    FileHandle.standardError.write("usage: ocr image\n".data(using: .utf8)!); exit(2)
}
let W = Double(cg.width), H = Double(cg.height)
let req = VNRecognizeTextRequest()
req.recognitionLevel = .accurate
req.usesLanguageCorrection = false
req.minimumTextHeight = 0.008
let handler = VNImageRequestHandler(cgImage: cg, options: [:])
try handler.perform([req])
var out: [[String: Any]] = []
for obs in req.results ?? [] {
    guard let c = obs.topCandidates(1).first else { continue }
    let b = obs.boundingBox
    out.append(["text": c.string, "x": Int(b.minX * W), "y": Int((1 - b.maxY) * H),
                "w": Int(b.width * W), "h": Int(b.height * H), "conf": Double(c.confidence)])
}
let meta: [String: Any] = ["width": Int(W), "height": Int(H), "lines": out]
let data = try JSONSerialization.data(withJSONObject: meta, options: [])
print(String(data: data, encoding: .utf8)!)
