# TCP vs UDP, quick notes

- TCP: connection based, ordered, retransmits lost packets. Web, email, file transfer.
- UDP: no connection, no ordering guarantee, lower overhead. DNS lookups, streaming, games.
- Pick TCP when every byte must arrive in order; pick UDP when speed matters more than a dropped packet.
- Neither encrypts by itself. TLS sits on top of TCP, DTLS on top of UDP.
