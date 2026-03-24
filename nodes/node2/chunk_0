import dns.message
import dns.query
import dns.rdatatype
import time

# Root server list
ROOT_SERVERS = [
    "198.41.0.4",     # a.root-servers.net
    "199.9.14.201",   # b.root-servers.net
    "192.33.4.12",    # c.root-servers.net
]

# Cache dictionary
cache = {}

def check_cache(domain):
    if domain in cache:
        record = cache[domain]
        if time.time() - record["timestamp"] < record["ttl"]:
            print("Cache HIT")
            return record["ip"]
        else:
            del cache[domain]
    print("Cache MISS")
    return None


def store_cache(domain, ip, ttl):
    cache[domain] = {
        "ip": ip,
        "ttl": ttl,
        "timestamp": time.time()
    }


def query_dns(server, domain):
    query = dns.message.make_query(domain, dns.rdatatype.A)

    try:
        response = dns.query.udp(query, server, timeout=3)
        return response
    except Exception:
        return None


def resolve(domain):

    cached = check_cache(domain)
    if cached:
        return cached

    server = ROOT_SERVERS[0]

    while True:

        print("Querying server:", server)

        response = query_dns(server, domain)

        if response is None:
            print("Server did not respond")
            return None

        # Answer section
        if response.answer:
            for ans in response.answer:
                for item in ans.items:
                    if item.rdtype == dns.rdatatype.A:
                        ip = item.address
                        ttl = ans.ttl
                        store_cache(domain, ip, ttl)
                        return ip

        # Additional section (next server IP)
        if response.additional:
            for additional in response.additional:
                for item in additional.items:
                    if item.rdtype == dns.rdatatype.A:
                        server = item.address
                        break

        # Authority section (need to resolve next NS)
        elif response.authority:
            for auth in response.authority:
                ns = auth.items[0].target.to_text()
                server = resolve(ns)

        else:
            print("Could not resolve further")
            return None


def main():
    while True:
        domain = input("\nEnter domain (or 'exit'): ")

        if domain == "exit":
            break

        ip = resolve(domain)

        if ip:
            print("Resolved IP:", ip)
        else:
            print("Resolution failed")


if __name__ == "__main__":
    main()