# Lab 3: Network Security (VPC / VNet / SG / NSG)

- **Objective:** Flag unrestricted SSH (`22/tcp`) exposure from the internet and missing flow logs.
- **Expected Secure Config:** Private subnets (`map_public_ip_on_launch = false`), deny internet SSH in SG/NSG, allow HTTPS only from intended CIDRs, enable VPC/NSG Flow Logs.
