from nullsec_ghost.core import CovertChannel,TimingChannel
c=CovertChannel()
for ch in ["dns","icmp","http_headers","timing"]:
    info=c.get_channel_info(ch)
    print(f"{ch}: {info['description']} [{info['stealth']}]")
encoded=c.encode_dns_payload("secret data")
print(f"\nDNS encoded: {encoded}")
t=TimingChannel()
print(f"Transfer 100 bytes: {t.estimate_transfer_time(100)}")
