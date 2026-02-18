import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_address = ('130.1.77.17',999)
print("Starting up on {} port {}".format(*server_address))
sock.bind(server_address)

sock.listen(1)


while True:
	print("Waiting for a connection")
	connection, client_address = sock.accept()
	try:
		print("Connection from:",client_address)
		while True:
			data = connection.recv(16)
			print("received {!r}".format(data))
			if data:
				print("Sending data back to the client")
				connection.sendall(data)
			else:
				print("No data form", client_address)
				break
	finally:
		print("Closing current connection")
		connection.close()
