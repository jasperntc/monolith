import os
import shutil
import sys

from markdown_to_html_node import markdown_to_html_node


def copy_recursive(src, dst):
    for entry in os.listdir(src):
        src_path = os.path.join(src, entry)
        dst_path = os.path.join(dst, entry)

        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} -> {dst_path}")
            shutil.copy(src_path, dst_path)
        else:
            if not os.path.exists(dst_path):
                os.mkdir(dst_path)
            copy_recursive(src_path, dst_path)


def copy_static_to_public(static_path, public_path):
    if os.path.exists(public_path):
        shutil.rmtree(public_path)

    os.mkdir(public_path)
    copy_recursive(static_path, public_path)


def extract_title(markdown):
    for line in markdown.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No h1 header found in markdown")


def generate_page(from_path, template_path, dest_path, basepath):
    print(
        f"Generating page from {from_path} to {dest_path} using {template_path}"
    )

    with open(from_path, "r", encoding="utf-8") as from_file:
        markdown = from_file.read()

    with open(template_path, "r", encoding="utf-8") as template_file:
        template = template_file.read()

    html_content = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    page = template.replace("{{ Title }}", title).replace("{{ Content }}", html_content)
    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')

    output_dir = os.path.dirname(dest_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as dest_file:
        dest_file.write(page)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for entry in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content, entry)
        output_path = os.path.join(dest_dir_path, entry)

        if os.path.isfile(content_path):
            if not content_path.endswith(".md"):
                continue

            html_path = os.path.splitext(output_path)[0] + ".html"
            generate_page(content_path, template_path, html_path, basepath)
        else:
            os.makedirs(output_path, exist_ok=True)
            generate_pages_recursive(content_path, template_path, output_path, basepath)


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    copy_static_to_public("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)


if __name__ == "__main__":
    main()