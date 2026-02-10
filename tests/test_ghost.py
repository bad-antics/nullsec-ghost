import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_ghost.core import CovertChannel,TimingChannel

class TestCovert(unittest.TestCase):
    def test_channel(self):
        c=CovertChannel()
        r=c.get_channel_info("dns")
        self.assertEqual(r["port"],53)
    def test_dns_encode(self):
        c=CovertChannel()
        encoded=c.encode_dns_payload("hello")
        self.assertTrue(encoded.endswith(".exfil.example.com"))
    def test_dns_roundtrip(self):
        c=CovertChannel()
        msg="test123"
        encoded=c.encode_dns_payload(msg)
        decoded=c.decode_dns_payload(encoded)
        self.assertEqual(decoded,msg)

class TestTiming(unittest.TestCase):
    def test_estimate(self):
        t=TimingChannel()
        r=t.estimate_transfer_time(10)
        self.assertEqual(r["bits"],80)

if __name__=="__main__": unittest.main()
