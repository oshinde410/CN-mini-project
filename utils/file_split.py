def split_file(file_path, chunk_size=1024 * 1024):
    chunks = []

    with open(file_path, "rb") as f:
        i = 0
        while True:
            data = f.read(chunk_size)
            if not data:
                break

            chunk_name = f"chunk_{i}"
            with open(chunk_name, "wb") as cf:
                cf.write(data)

            chunks.append(chunk_name)
            i += 1

    return chunks