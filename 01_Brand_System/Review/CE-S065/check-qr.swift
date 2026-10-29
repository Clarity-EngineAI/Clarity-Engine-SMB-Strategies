import Foundation
import AppKit
import Vision

let imageURL = URL(fileURLWithPath: CommandLine.arguments[1])
let nsImage = NSImage(contentsOf: imageURL)!
let representation = NSBitmapImageRep(data: nsImage.tiffRepresentation!)!
let request = VNDetectBarcodesRequest()
request.symbologies = [.qr]
let handler = VNImageRequestHandler(cgImage: representation.cgImage!, options: [:])
try handler.perform([request])
let payloads = (request.results ?? []).compactMap { $0.payloadStringValue }
print(payloads.joined(separator: "\n"))
if payloads != ["https://www.ClarityEngine.co.nz/monthly"] { exit(1) }
