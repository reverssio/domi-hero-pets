"""Read non-interlaced RGBA8 PNGs and arrange frames without resampling."""

import struct
import zlib

SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read(path, *, decode=True):
    check(not path.is_symlink() and path.stat().st_size <= 12 * 1024**2,
          f"{path}: expected a PNG file up to 12 MiB")
    return read_bytes(path.read_bytes(), path, decode=decode)


def read_bytes(data, path, *, decode=True):
    check(data.startswith(SIGNATURE), f"{path}: invalid PNG signature")
    chunks = bytearray()
    offset = len(SIGNATURE)
    size = None
    while True:
        check(offset + 12 <= len(data), f"{path}: incomplete PNG")
        length, tag = struct.unpack_from(">I4s", data, offset)
        end = offset + 8 + length
        check(end + 4 <= len(data), f"{path}: truncated PNG chunk")
        crc = struct.unpack_from(">I", data, end)[0]
        check(zlib.crc32(data[offset + 4:end]) == crc, f"{path}: invalid PNG CRC")
        body = data[offset + 8:end]
        if size is None:
            check(tag == b"IHDR" and len(body) == 13, f"{path}: expected IHDR")
            w, h = size = struct.unpack_from(">II", body)
            check(body[8:] == bytes([8, 6, 0, 0, 0]), f"{path}: need non-interlaced 8-bit RGBA")
            check(0 < w <= 4096 and 0 < h <= 4096 and w * h * 4 <= 24 * 1024**2,
                  f"{path}: exceeds Domi's sheet limits")
        elif tag == b"IDAT":
            chunks.extend(body)
        elif tag == b"IEND":
            check(not body and end + 4 == len(data), f"{path}: invalid IEND")
            break
        else:
            check(tag[0] & 32 and tag != b"acTL", f"{path}: unsupported chunk {tag!r}")
        offset = end + 4

    stride = w * 4
    decoder = zlib.decompressobj()
    expected = (stride + 1) * h
    rows = decoder.decompress(chunks, expected + 1)
    check(decoder.eof and not decoder.unused_data and len(rows) == expected,
          f"{path}: invalid PNG image data")
    if not decode:
        check(max(rows[::stride + 1]) <= 4, f"{path}: invalid filter byte")
        return size
    pixels = bytearray()
    prev = bytes(stride)
    for pos in range(0, expected, stride + 1):
        mode = rows[pos]
        check(mode <= 4, f"{path}: invalid filter byte")
        line = bytearray(rows[pos + 1:pos + 1 + stride])
        if mode:
            for i in range(stride):
                left = line[i - 4] if i >= 4 else 0
                above = prev[i]
                if mode == 4:  # Paeth predictor
                    diag = prev[i - 4] if i >= 4 else 0
                    p = left + above - diag
                    da, db, dc = abs(p - left), abs(p - above), abs(p - diag)
                    prediction = left if da <= min(db, dc) else above if db <= dc else diag
                else:
                    prediction = (left, above, (left + above) // 2)[mode - 1]
                line[i] = (line[i] + prediction) & 255
        pixels.extend(line)
        prev = line
    return size, bytes(pixels)


def chunk(tag, payload):
    body = tag + payload
    return struct.pack(">I", len(payload)) + body + struct.pack(">I", zlib.crc32(body))


def sheet(w, h, cells, cols):
    rows = (len(cells) + cols - 1) // cols
    check(0 < w * cols <= 4096 and 0 < h * rows <= 4096 and
          w * h * cols * rows * 4 <= 24 * 1024**2, "reduce frame size or unique cells")
    header = struct.pack(">IIBBBBB", w * cols, h * rows, 8, 6, 0, 0, 0)
    data = bytearray()
    for base in range(0, len(cells), cols):
        strip = cells[base:base + cols]
        pad = bytes((cols - len(strip)) * w * 4)
        for offset in range(0, w * h * 4, w * 4):
            data.append(0)
            for cell in strip:
                data.extend(cell[offset:offset + w * 4])
            data.extend(pad)
    return (SIGNATURE + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(data, 9))
            + chunk(b"IEND", b""))
