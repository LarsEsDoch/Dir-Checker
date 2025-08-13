import os
from collections import defaultdict

executable_extensions = {
    '.exe', '.com', '.scr', '.pif', '.cmd', '.bat', '.vbs',
    '.wsf', '.wsh', '.msc', '.gadget', '.inf', '.ins', '.inx', '.isu',
    '.job', '.msp', '.mst', '.paf', '.reg', '.rgs', '.msi', '.cab',
    '.shb', '.shs', '.u3p', '.ws', '.application', '.mde', '.ade',
    '.adp', '.mda', '.mdz', '.mdw', '.mdf', '.chm', '.hlp', '.hpj', '.ops', '.prg',
    '.jar', '.dex', '.apk', '.xap', '.appx', '.msix'
}

system_library_extensions = {
    '.dll', '.so', '.dylib', '.sys', '.drv', '.ocx', '.ax', '.cpl', '.lib', '.a',
    '.framework', '.bundle', '.kext', '.ko', '.mod'
}

script_extensions = {
    '.sh', '.bash', '.zsh', '.fish', '.csh', '.tcsh', '.pl',
    '.php', '.asp', '.aspx', '.jsp', '.class', '.lua', '.ps1', '.psm1',
    '.psd1', '.vb', '.vba', '.r', '.m', '.go', '.rs', '.scala',
    '.groovy', '.awk', '.sed', '.coffee', '.ts', '.jsx', '.tsx', '.vue', '.pssc',
    '.hta', '.wsc', '.sct', '.jse', '.vbe', '.ps1xml'
}

archive_extensions = {
    '.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz', '.ace',
    '.arc', '.arj', '.lzh', '.zoo', '.pak', '.pk3', '.pk4',
    '.lz', '.lz4', '.zst', '.z', '.sit', '.sitx', '.sea', '.hqx',
    '.deb', '.ipa', '.egg', '.whl'
}

document_extensions = {
    '.doc', '.dot', '.xls', '.xlt', '.ppt', '.pot', '.pps', '.docx', '.xlsx',
    '.pdf', '.rtf', '.odt', '.ods', '.odp', '.odg', '.odf', '.ott', '.ots',
    '.otp', '.wpd', '.wps', '.pages', '.numbers', '.key', '.epub', '.mobi',
    '.pptx'
}

binary_data_extensions = {
    '.bin', '.dat', '.tmp', '.temp', '.cache', '.swap', '.dmp', '.core',
    '.mem', '.mdmp', '.crash', '.stackdump', '.backup', '.bak', '.old', '.orig',
    '.save', '.sav', '.part', '.crdownload', '.download'
}

application_extensions = {
    '.app', '.rpm', '.pkg', '.dmg', '.iso', '.toast', '.vcd',
    '.flatpak', '.snap', '.appimage', '.run', '.tar.gz', '.tar.bz2',
    '.tar.xz', '.tgz', '.tbz2', '.txz'
}

database_extensions = {
    '.db', '.sqlite', '.sqlite3', '.db3', '.mdb', '.accdb', '.dbf', '.fdb',
    '.gdb', '.nsf', '.ntf', '.odb', '.frm', '.myd', '.myi', '.ibd'
}

email_web_extensions = {
    '.eml', '.msg', '.oft', '.ost', '.pst', '.htm',
    '.mht', '.mhtml', '.xhtml', '.xml', '.rss', '.atom', '.webarchive'
}

multimedia_extensions = {
    '.swf', '.fla', '.flv', '.wmv', '.asf', '.asx', '.wma', '.wax', '.wmx', '.ogg',
    '.wm', '.mp3', '.wav', '.avi', '.mov', '.mpg', '.mpeg', '.mkv', '.mp4', '.flac',
    '.aac', '.m4a', '.m4v', '.3gp', '.3g2', '.f4v', '.webm', '.vob', '.ogv',
    '.dv', '.amv', '.m2v', '.m4p', '.mp2', '.mpe', '.mpv', '.mxf', '.roq',
    '.nsv', '.yuv', '.rm', '.rmvb', '.amr', '.oga', '.spx'
}

config_extensions = {
    '.ini', '.cfg', '.conf', '.config', '.prefPane', '.json', '.yaml',
    '.yml', '.toml', '.properties', '.env', '.rc', '.profile', '.bashrc',
    '.zshrc', '.vimrc', '.gitconfig', '.editorconfig'
}

vm_disk_extensions = {
    '.vmdk', '.vdi', '.vhd', '.vhdx', '.qcow', '.qcow2', '.img', '.raw', '.ova',
    '.ovf', '.vmx', '.vmc', '.vpc', '.avhd', '.hdd', '.parallels'
}

other_dangerous_extensions = {
    '.torrent', '.magnet', '.scf', '.desktop', '.action', '.workflow', '.service',
    '.timer', '.mount', '.automount', '.device', '.path', '.socket', '.target',
    '.slice', '.scope', '.plist', '.command', '.terminal', '.lnk', '.url', '.website',
    '.webloc', '.settingcontent-ms', '.themepack', '.deskthemepack', '.search-ms',
    '.searchConnector-ms', '.library-ms', '.contact', '.group', '.mcf', '.printerexport'
}

text_extensions = {
    '.txt', '.md', '.rst', '.asciidoc', '.textile', '.org', '.wiki', '.tex',
    '.latex', '.log', '.readme', '.changelog', '.license', '.authors'
}

image_extensions = {
    '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.svg', '.webp',
    '.ico', '.icns', '.psd', '.ai', '.eps', '.raw', '.cr2', '.nef', '.dng',
    '.heic', '.heif', '.avif'
}

font_extensions = {
    '.ttf', '.otf', '.woff', '.woff2', '.eot', '.fon', '.pfb', '.pfm', '.afm'
}

certificate_key_extensions = {
    '.pem', '.crt', '.cer', '.der', '.p12', '.pfx', '.p7b', '.p7c', '.key',
    '.pub', '.gpg', '.asc', '.sig', '.csr'
}

source_code_extensions = {
    '.c', '.cpp', '.cxx', '.cc', '.h', '.hpp', '.hxx', '.java', '.cs',
    '.js', '.html', '.css', '.scss', '.sass', '.less', '.py',
    '.rb', '.swift', '.kt', '.clj', '.hs', '.ml',
    '.fs', '.pas', '.asm', '.s', '.sql', '.pm'
}

macro_document_extensions = {
    '.docm', '.xlsm', '.pptm', '.dotm', '.xltm', '.potm', '.ppsm',
    '.xlam', '.ppam', '.docb', '.dotx'
}

disable_extensions = False
custom = True
standard_dir = "C:\\AI_Models"
locate_files = ['.exe', '.vbs', '.dat', '.bat']
delete_files = False

def print_red(text):
    print(f"\033[91m{text}\033[0m")

def print_orange(text):
    print(f"\033[93m{text}\033[0m")

def count_file_types(directory, locate, delete):
    file_types = defaultdict(int)

    try:
        for root, _, files in os.walk(directory):
            for file in files:
                extension = os.path.splitext(file)[1].lower()
                if extension:
                    if extension in locate:
                        print(f"Located: {os.path.join(root, file)}")
                        if delete:
                            os.remove(os.path.join(root, file))
                            print(f"Deleted: {os.path.join(root, file)}")
                    file_types[extension] += 1
                else:
                    if "." in locate:
                        print(f"Located: {os.path.join(root, file)}")
                        if delete:
                            os.remove(os.path.join(root, file))
                            print(f"Deleted: {os.path.join(root, file)}")
                    file_types['no extension'] += 1

        return file_types
    except Exception as e:
        print(f"Error scanning directory: {e}")
        return None


def main():
    if custom:
        directory = input("Enter directory path to scan (press Enter for current directory): ").strip()
        if disable_extensions:
            locate = []
            delete = False
        else:
            print("Enter file extensions to locate location/path")
            print("Example: .exe,.vbs,.dat")
            locate = input("Locate (comma-separated, . for no extension, enter to skip): ").strip().split(',')
            print("Delete located files?")
            print_red("WARNING: This will delete files permanently! Use with caution!")
            delete = input("Delete (y/n): ").strip().lower() == 'y'
    else:
        directory = standard_dir
        if disable_extensions:
            locate = []
            delete = False
        else:
            locate = locate_files
            delete = delete_files

    if not os.path.exists(directory):
        print("Error: Directory does not exist!")
        return

    file_types = count_file_types(directory, locate, delete)

    if file_types:
        print("\nFile types found:")
        print("-" * 30)
        executable_files = sorted((ext, count) for ext, count in file_types.items() if ext in executable_extensions)
        if executable_files:
            print_red("\n! Executable files !:")
            for ext, count in executable_files:
                print(f"{ext:<15} : {count:>5} files")

        system_files = sorted((ext, count) for ext, count in file_types.items() if ext in system_library_extensions)
        if system_files:
            print("\nSystem and library files:")
            for ext, count in system_files:
                print(f"{ext:<15} : {count:>5} files")

        script_files = sorted((ext, count) for ext, count in file_types.items() if ext in script_extensions)
        if script_files:
            print_red("\n! Script files !:")
            for ext, count in script_files:
                print(f"{ext:<15} : {count:>5} files")

        archive_files = sorted((ext, count) for ext, count in file_types.items() if ext in archive_extensions)
        if archive_files:
            print_orange("\n! Archive files:")
            for ext, count in archive_files:
                print(f"{ext:<15} : {count:>5} files")

        document_files = sorted((ext, count) for ext, count in file_types.items() if ext in document_extensions)
        if document_files:
            print("\nDocument files:")
            for ext, count in document_files:
                print(f"{ext:<15} : {count:>5} files")

        binary_files = sorted((ext, count) for ext, count in file_types.items() if ext in binary_data_extensions)
        if binary_files:
            print_orange("\n! Binary, encrypted and data files:")
            for ext, count in binary_files:
                print(f"{ext:<15} : {count:>5} files")

        application_files = sorted((ext, count) for ext, count in file_types.items() if ext in application_extensions)
        if application_files:
            print_red("\n! Application files !:")
            for ext, count in application_files:
                print(f"{ext:<15} : {count:>5} files")

        database_files = sorted((ext, count) for ext, count in file_types.items() if ext in database_extensions)
        if database_files:
            print("\nDatabase files:")
            for ext, count in database_files:
                print(f"{ext:<15} : {count:>5} files")

        email_files = sorted((ext, count) for ext, count in file_types.items() if ext in email_web_extensions)
        if email_files:
            print("\nEmail and web files:")
            for ext, count in email_files:
                print(f"{ext:<15} : {count:>5} files")

        multimedia_files = sorted((ext, count) for ext, count in file_types.items() if ext in multimedia_extensions)
        if multimedia_files:
            print("\nMultimedia files:")
            for ext, count in multimedia_files:
                print(f"{ext:<15} : {count:>5} files")

        config_files = sorted((ext, count) for ext, count in file_types.items() if ext in config_extensions)
        if config_files:
            print("\nConfiguration files:")
            for ext, count in config_files:
                print(f"{ext:<15} : {count:>5} files")

        vm_files = sorted((ext, count) for ext, count in file_types.items() if ext in vm_disk_extensions)
        if vm_files:
            print_orange("\n! VM and disk image files:")
            for ext, count in vm_files:
                print(f"{ext:<15} : {count:>5} files")

        dangerous_files = sorted((ext, count) for ext, count in file_types.items() if ext in other_dangerous_extensions)
        if dangerous_files:
            print_red("\n! Potentially dangerous files !:")
            for ext, count in dangerous_files:
                print(f"{ext:<15} : {count:>5} files")

        text_files = sorted((ext, count) for ext, count in file_types.items() if ext in text_extensions)
        if text_files:
            print("\nText files:")
            for ext, count in text_files:
                print(f"{ext:<15} : {count:>5} files")

        image_files = sorted((ext, count) for ext, count in file_types.items() if ext in image_extensions)
        if image_files:
            print("\nImage files:")
            for ext, count in image_files:
                print(f"{ext:<15} : {count:>5} files")

        font_files = sorted((ext, count) for ext, count in file_types.items() if ext in font_extensions)
        if font_files:
            print("\nFont files:")
            for ext, count in font_files:
                print(f"{ext:<15} : {count:>5} files")

        cert_files = sorted((ext, count) for ext, count in file_types.items() if ext in certificate_key_extensions)
        if cert_files:
            print_orange("\n! Certificate and key files:")
            for ext, count in cert_files:
                print(f"{ext:<15} : {count:>5} files")

        source_files = sorted((ext, count) for ext, count in file_types.items() if ext in source_code_extensions)
        if source_files:
            print_orange("\n! Source code files:")
            for ext, count in source_files:
                print(f"{ext:<15} : {count:>5} files")

        other_files = sorted((ext, count) for ext, count in file_types.items()
                             if ext not in executable_extensions
                             and ext not in system_library_extensions
                             and ext not in script_extensions
                             and ext not in archive_extensions
                             and ext not in document_extensions
                             and ext not in binary_data_extensions
                             and ext not in application_extensions
                             and ext not in database_extensions
                             and ext not in email_web_extensions
                             and ext not in multimedia_extensions
                             and ext not in config_extensions
                             and ext not in vm_disk_extensions
                             and ext not in other_dangerous_extensions
                             and ext not in text_extensions
                             and ext not in image_extensions
                             and ext not in font_extensions
                             and ext not in certificate_key_extensions
                             and ext not in source_code_extensions)
        if other_files:
            print("\nOther files:")
            for ext, count in other_files:
                print(f"{ext:<15} : {count:>5} files")


if __name__ == "__main__":
    main()
