import os


def get_files_info(working_directory, directory="."):
    try:
        path = os.path.join(working_directory, directory)
    except Exception as x:
        return str(x)
    if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(path):
        return f'Error: "{directory}" is not a directory'
    try:
        content_names = os.listdir(path)
        content_pathes = list(map(lambda x: path + "/" + x, content_names))
        content_sizes = list(map(lambda item: os.path.getsize(item), content_pathes))
        is_content_dir = list(map(lambda item: str(os.path.isdir(item)), content_pathes))
    except Exception as x:
        return str(x)
    info_list = list(map(lambda N, S, D: f"- {N}: file_size={S} bytes, is_dir={D}", content_names, content_sizes, is_content_dir))
    return "\n".join(info_list)


