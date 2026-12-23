class SequentialDisk:
    def __init__(self, total_blocks):
        self.total_blocks = total_blocks
        self.bitmap = [0] * total_blocks
        self.directory = {}

    def allocate_file(self, filename, start_block, length):
        if filename in self.directory:
            return False, f"File '{filename}' already exists"
        if start_block < 0 or length <= 0 or start_block + length > self.total_blocks:
            return False, f"Requested range [{start_block}..{start_block + length - 1}] out of disk bounds"
        if any(self.bitmap[b] == 1 for b in range(start_block, start_block + length)):
            return False, f"Block conflict detected in range [{start_block}..{start_block + length - 1}]"

        for b in range(start_block, start_block + length):
            self.bitmap[b] = 1
        self.directory[filename] = {"start": start_block, "length": length}
        return True, f"Allocated '{filename}' at blocks {start_block}..{start_block + length - 1}"

    def delete_file(self, filename):
        if filename not in self.directory:
            return False, f"File '{filename}' not found"
        entry = self.directory.pop(filename)
        for b in range(entry["start"], entry["start"] + entry["length"]):
            self.bitmap[b] = 0
        return True, f"Deleted '{filename}', freed {entry['length']} blocks"

    def largest_free_span(self):
        best = 0
        curr = 0
        for bit in self.bitmap:
            if bit == 0:
                curr += 1
                best = max(best, curr)
            else:
                curr = 0
        return best

    def print_status(self):
        print("\n=== DIRECTORY TABLE ===")
        print(f"{'Filename':<16} | {'Start Block':<11} | {'Length':<6} | Blocks Allocated")
        print("-" * 56)
        for name, info in self.directory.items():
            blocks = list(range(info["start"], info["start"] + info["length"]))
            print(f"{name:<16} | {info['start']:<11} | {info['length']:<6} | {blocks}")
        free_blocks = self.bitmap.count(0)
        print(f"\nDisk Bitmap ({self.total_blocks} blocks): {''.join(str(b) for b in self.bitmap)}")
        print(f"Free Blocks: {free_blocks} | Largest Contiguous Free Span: {self.largest_free_span()}")


def main():
    disk = SequentialDisk(20)
    operations = [
        ("alloc", "kernel.bin", 0, 5),
        ("alloc", "notes.txt", 5, 4),
        ("alloc", "report.pdf", 10, 5),
        ("alloc", "overlap.dat", 4, 3),
        ("alloc", "overflow.img", 17, 5),
        ("delete", "notes.txt", 0, 0),
        ("alloc", "video.mp4", 5, 6),
        ("alloc", "config.ini", 5, 3),
    ]

    print("=== SEQUENTIAL (CONTIGUOUS) FILE ALLOCATION SIMULATION ===")
    for op, name, start, length in operations:
        if op == "alloc":
            ok, msg = disk.allocate_file(name, start, length)
        else:
            ok, msg = disk.delete_file(name)
        tag = "OK" if ok else "REJECTED"
        print(f"  [{tag:<8}] {msg}")

    disk.print_status()


if __name__ == "__main__":
    main()
