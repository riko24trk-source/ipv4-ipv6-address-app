import ipaddress
import unittest

class TestIPAddress(unittest.TestCase):

    # Menguji alamat IPv4 yang valid
    def test_ipv4_valid(self):
        alamat = ipaddress.ip_address("192.168.1.1")
        self.assertEqual(alamat.version, 4)

    # Menguji alamat IPv6 yang valid
    def test_ipv6_valid(self):
        alamat = ipaddress.ip_address("2001:db8::1")
        self.assertEqual(alamat.version, 6)

    # Menguji alamat IP yang tidak valid
    def test_ip_invalid(self):
        with self.assertRaises(ValueError):
            ipaddress.ip_address("192.168.1.999")


if __name__ == "__main__":
    unittest.main()
