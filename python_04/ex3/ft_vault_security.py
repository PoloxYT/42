def secure_archive(f: str, p: str  = "read", c: str = "") -> tuple[bool, str]:
    try:
        if (p == 'read'):
            p = 'r'
            with open(f, p) as file_opened:
                content = file_opened.read()
                return (True, content)
        elif (p == 'write'):
            p = 'w'
            with open(f, p) as file_opened:
                file_opened.write(c)
                return (True, 'Content successfully written to file')
        return (False, "Bad Action Letter")
    except FileExistsError as e:
        strerror = ""
        strerror = f"{e}"
        return (False, strerror)
    except FileNotFoundError as e:
        strerror = ""
        strerror = f"{e}"
        return (False, strerror)
    except PermissionError as e:
        strerror = ""
        strerror = f"{e}"
        return (False, strerror)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    print("")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive('/not/existing/file', 'read'))
    print("")
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive('password.txt', 'read'))
    print("")
    print("Using 'secure_archive' to read from a regular file:")
    content = secure_archive('ancient_fragment.txt', 'read')
    print(content)
    print("")
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive('test.txt', 'write', content[1]))
