# DNS resolution notes

How a hostname becomes an IP address:

1. Browser and OS caches are checked first.
2. The recursive resolver asks a root server.
3. The root points to the TLD server, for example .com.
4. The TLD points to the domain authoritative server.
5. The authoritative server returns the A or AAAA record.

The answer is cached for the TTL the record sets, so lower TTL means fresher answers but more lookups.
