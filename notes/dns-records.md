# DNS records I keep mixing up

- A: name to an IPv4 address
- AAAA: name to an IPv6 address
- CNAME: one name pointing at another name
- MX: mail servers for the domain, with a priority number
- TXT: plain text, often used to prove ownership or set mail policy
- NS: the nameservers that answer for the domain

Simple check I use: if the value looks like an address it is probably A or AAAA. If it points to another hostname, think CNAME, MX or NS.
