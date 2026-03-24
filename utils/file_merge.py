def merge_chunks(chunk_paths, output_file):
    with open(output_file, "wb") as out:
        for path in chunk_paths:
            with open(path, "rb") as f:
                out.write(f.read())