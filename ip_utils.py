def ip_to_binary(ip_address: str) -> str:

    octets=ip_address.split('.')
    binary_octets=[f'{int(octet):08b}' for octet in octets]
    
    return "".join(binary_octets)

def get_network_prefix(ip_cidr: str) -> str:
    try:
        ip_address, prefix_len_str=ip_cidr.split('/')
        prefix_len=int(prefix_len_str)
    except ValueError:
        return "Invalid CIDR Format"
    
    full_bin_ip=ip_to_binary(ip_address)
    return full_bin_ip[:prefix_len]
    
if __name__ == "__main__":
    print("\t\t\t\t\t\t\t\t--- Testing Part 1: ip_utils.py ---\n")
    
    test_ip_1="192.168.1.1"
    expected_bin_1="11000000101010000000000100000001"
    print(f"ip_to_binary('{test_ip_1}')")
    result_bin_1=ip_to_binary(test_ip_1)
    print(f"   Result: {result_bin_1}")
    print(f" Expected: {expected_bin_1}")
    assert result_bin_1 == expected_bin_1
    
    test_ip_2="200.23.16.0"
    expected_bin_2="11001000000101110001000000000000"
    print(f"\nip_to_binary('{test_ip_2}')")
    result_bin_2=ip_to_binary(test_ip_2)
    print(f"   Result: {result_bin_2}")
    print(f" Expected: {expected_bin_2}")
    assert result_bin_2 == expected_bin_2
    
    test_cidr="200.23.16.0/23"
    expected_prefix="11001000000101110001000"
    print(f"\nget_network_prefix('{test_cidr}')")
    result_prefix=get_network_prefix(test_cidr)
    print(f"   Result: {result_prefix}")
    print(f" Expected: {expected_prefix}")
    assert result_prefix == expected_prefix
