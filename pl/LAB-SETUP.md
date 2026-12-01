# CyberSparring — konfiguracja maszyn wirtualnych

## 1. Standard sieci

Poniższa adresacja jest domyślna, o ile scenariusz nie stanowi inaczej. Jest to podsieć CIDR, nie historyczna klasa adresowa.

- Sieć: `192.168.56.0/29`
- Maska: `255.255.255.248`
- Broadcast: `192.168.56.7`
- Brama i DNS: nie ustawiaj dla interfejsu laboratoryjnego.
- Adresacja statyczna, DHCP wyłączony.

| Adres | Przeznaczenie |
|---|---|
| 192.168.56.1 | RED — maszyna podstawowa |
| 192.168.56.2 | RED — maszyna dodatkowa |
| 192.168.56.3 | Rezerwa — za zgodą organizatora |
| 192.168.56.4 | BLUE — maszyna podstawowa |
| 192.168.56.5 | BLUE — maszyna dodatkowa |
| 192.168.56.6 | Rezerwa lub interfejs hosta w wariancie Host-only |

Nie trzeba wykorzystywać wszystkich adresów. Jeżeli podsieć koliduje z istniejącą siecią, uzgodnij inną prywatną podsieć /29, zachowując względny przydział adresów.

## 2. VirtualBox — Internal Network (zalecane)

1. Zamknij wszystkie maszyny wirtualne.
2. Dla każdej VM otwórz Ustawienia → Sieć → Karta 1.
3. Włącz kartę, wybierz **Internal Network / Sieć wewnętrzna**.
4. Ustaw identyczną nazwę sieci, np. `cs-lab` (unikalną dla sparingu na danym hoście).
5. Sprawdź opcję podłączonego kabla. Pozostaw tryb promiscuous na Deny, chyba że scenariusz wymaga monitorowania ruchu i zezwala na zmianę.
6. Wyłącz inne karty na czas sparingu. Nie używaj Bridged Adapter ani przekierowania portów.
7. Uruchom VM i skonfiguruj adresację statyczną w systemach gości.

Internal Network łączy VM działające na tym samym hoście VirtualBox. Nie zapewnia dostępu z hosta ani automatycznej łączności między różnymi komputerami fizycznymi. Jeśli zespoły pracują na osobnych komputerach, uzgodnij z organizatorem izolowane środowisko lub przeniesienie VM przed sparingiem.

## 3. VirtualBox — Host-only (wariant)

Użyj, gdy konieczny jest dostęp z systemu gospodarza.

1. W narzędziu zarządzania sieciami VirtualBox utwórz sieć Host-only (nazwa opcji zależy od wersji i systemu).
2. Ustaw adres interfejsu hosta `192.168.56.6`, maskę `255.255.255.248` i wyłącz DHCP.
3. Podłącz każdą VM do tej samej sieci Host-only.
4. Ustaw adresy gości zgodnie z tabelą. Nie używaj `.6` dla VM.
5. Sprawdź, że host nie przekazuje ruchu z laboratorium do sieci zewnętrznych (routing, ICS, mosty).

Host nie jest celem testów. W tym wariancie pozostaje tylko jeden wolny adres rezerwowy (.3).

## 4. Adresacja w systemie gościa

Użyj mechanizmu konfiguracji właściwego dla systemu: NetworkManager, Netplan, systemd-networkd, ifupdown lub ustawień IPv4 Windows. Adres ma być trwały po restarcie.

Przykład tymczasowej konfiguracji Linux BLUE (zastąp `enp0s3` rzeczywistą nazwą dedykowanego interfejsu):

```bash
ip -br link
sudo ip link set enp0s3 up
sudo ip address add 192.168.56.4/29 dev enp0s3
ip -br address
ip route
```

Przed użyciem sprawdź, czy interfejs nie ma sprzecznej konfiguracji DHCP lub innego adresu. Polecenie `ip address add` nie zapewnia trwałości.

RED stosuje odpowiednio `.1/29`. W Windows ustaw statyczny adres IPv4 i maskę w ustawieniach dedykowanej karty, bez bramy i DNS.

## 5. Weryfikacja

Linux:

```bash
ip -br address
ip route
ping -c 3 192.168.56.4  # przykład z RED
```

Windows (PowerShell):

```powershell
Get-NetIPConfiguration
Get-NetRoute -AddressFamily IPv4
Test-Connection 192.168.56.4 -Count 3
```

Dla aplikacji WWW sprawdź z RED lub hosta (Host-only) rzeczywisty adres i port usługi, np. `curl http://192.168.56.4:8080/`. Dostosuj protokół i port do aplikacji. Brak odpowiedzi ICMP może wynikać z zapory, dlatego sprawdź też właściwą usługę. Aplikacja nasłuchująca wyłącznie na localhost nie będzie dostępna z drugiej VM.

## 6. Dowód przygotowania środowiska

W `blue/environment.md` zapisz ustawienia VM i wyniki sprawdzenia. W `common/handover.md` podaj tylko dane potrzebne RED do połączenia i wynik odbioru. Krótki wynik polecenia wystarczy; zrzut ekranu jest opcjonalny. Nie ujawniaj sekretów ani zbędnych danych hosta.

Przed sparingiem wykonaj snapshot. Aktualizacje i instalację pakietów przeprowadź przed etapem testów, przy użyciu kontrolowanego dostępu do Internetu; następnie odłącz kartę NAT. Nie wystawiaj celowo podatnych systemów do sieci publicznych.

Źródło: [VirtualBox — dokumentacja](https://www.virtualbox.org/wiki/Documentation).
