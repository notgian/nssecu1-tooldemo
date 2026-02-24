# NSSECU1 Tool Demo Files
This repository can be used to host files for our nssecu1 tool demo. 

## Burp Suite Demo – Intercepting & Brute Forcing with DVWA
Made by: Enzo Campo

Original document may be found [here](https://docs.google.com/document/d/1zfj0Gn7mD03F0OdHQ0zwCXS3YnylOptf31f_nDUZTiE/edit?usp=sharing)

### Setup 

Pull the docker container from docker hub:

```shell
docker pull vulnerables/web-dvwa
```

Run the following command to launch the vulnerable web app:

```shell
sudo docker run -d -p 80:80 vulnerables/web-dvwa
```

Verify it's running on another terminal:

```shell
sudo docker ps
```
Once confirmed, open your browser and navigate to http://127.0.0.1/setup.php. DVWA should be live.

## Part 1 – Intercepting & Modifying a Login Request

**Step 1 – Test without interception**

Open Burp Suite and make sure **Intercept is OFF**.

Go to the DVWA login page http://127.0.0.1/login.php and enter intentionally wrong credentials:

* **Username:** wrongadmin  
* **Password:** wrongpassword

Submit the form, you'll see a login error. This is the expected behaviour with no interception.

---

**Step 2 – Intercept and modify the request**

Now turn **Intercept ON** in Burp Suite's Proxy tab.

Submit the same wrong credentials again:

* **Username:** wrongadmin  
* **Password:** wrongpassword

This time, Burp Suite catches the request before it reaches the server. In the intercepted request, locate the username and password fields and **modify them** to:

* **Username:** admin  
* **Password:** password

Forward the modified request. You'll be logged into DVWA as admin — even though you never typed the correct credentials in the browser.

Turn **Intercept OFF** once you're in.

---

## Part 2 – Brute Forcing with Intruder

**Step 1 – Navigate to the Brute Force page**

Inside DVWA, go to the **Brute Force** section from the left menu.

---

**Step 2 – Capture and send the request to Intruder**

Turn **Intercept ON**.

Submit any login attempt on the Brute Force page. When Burp Suite catches the request, place your cursor in the **username field value** and add 1 as a placeholder (this marks the position for Intruder).

Right-click the intercepted request and select **Send to Intruder**.

Turn **Intercept OFF**.

---

**Step 3 – Identify the correct password**

In the **Intruder** tab, set your payload list — a wordlist of common passwords — and run the attack.

Once the attack completes, sort the results by **response length**. The request with a **noticeably longer response length** than the rest is the successful one — that's the correct password.

---


## Wireshark Demo
Made by: Gian Ortha

Using a simple python script, we will spoof packets that can be picked up by Wireshark.

### Running
Run the python script. From the repo's root directory:

```shell
# requires scapy, which should already be on kali
# if you don't have scapy, run   pip install scapy
sudo python3 ./wireshark-spoof/spoof.py

```
### Demo Directions
This subsection will elaborate on how the demo will go for wireshark in terms of in what order I (Gian) will say things and what I will point out.

1. Open up Wireshark. Gian will explain what this front page is w/ the interfaces.
2. Select the interface eth0 (Gian will mention it and when to do so)
3. Wait until a packet shows up and click on at least the first one. Gian will go over what information you can find in this packet.
    - Source and destination addresses
    - Protocol
    - Length
    - Data
        - Different network layer specific information
        - Hex dump on the bottom right
3a. If no packets appear, Just open the browser and/or open a new tab. It should give us some packets to view.
4. Restart the packet capture once mentioned, and then Gian will mention the filter. Type the filter `dns`
5. Open up a browser type 'github.com' (NOTE: cannot be reloading a page due to browser caching... I think)
6. Switch back to wireshark and see the github DNS queries. Do not end the packet capture.
8. Gian will mention the script. Start it in the background and switch back to wireshark. When prompted, enter the filter `dns.qry.name=='maliciousdomain.com'`. Note that this is only an example and a hypothetical domain.
9. Gian will mention something about suspicious or unknown IPs. Look for an packet with a destination IP address **206.168.34.44**. Copy the IP address with the [https://www.abuseipdb.com/](https://www.abuseipdb.com/)** (May choose to drop the website thing if need be for time)

### Demo TL;DR and Overview
- Show the Wiresharks ui and the (network) interaces
- Show what a captured packet looks like
- Show the feature of packet filters using the filter `dns` and by opening github.com in a browser
- Use the script and show how to filter by the dns.qry.name to find a query to an unwanted website 
- Use the script to show how we can find unwanted or unknown IPs
