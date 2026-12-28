# file operations
def server_conf_update(file_path, key, value):

    with open(file_path, 'r') as config_file:
        lines = config_file.readlines()

    with open(file_path, 'w') as config_file:
        for line in lines:
            if line.startswith(key + ' ='):
                config_file.write(f"{key} = {value}\n")
            else:
                config_file.write(line)

server_conf_update('server.conf', 'MAX_CONNECTIONS', '600')
