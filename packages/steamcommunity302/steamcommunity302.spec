%global debug_package %{nil}
%global __os_install_post %{nil}
%global _build_id_links none
%global __provides_exclude_from ^(/opt/%{name}|/usr/lib/%{name})/.*$
%global __requires_exclude_from ^(/opt/%{name}|/usr/lib/%{name})/.*$
%global package_version 14.0.02

%ifarch x86_64
%global upstream_arch x64
%endif
%ifarch aarch64
%global upstream_arch arm64
%endif

Name:           steamcommunity302
Version:        %{package_version}
Release:        1%{?dist}
Summary:        Steam and GitHub reverse proxy acceleration tool
Summary(zh_CN): 羽翼城制作的 Steam、Github 等反代加速工具

License:        CC-BY-NC-4.0
URL:            https://www.dogfight360.com/blog/18682/
Source0:        https://www.dogfight360.com/Usbeam/V15/Steamcommunity_302_%{version}_Linux_WebKit_%{upstream_arch}.AppImage
Source1:        s302

ExclusiveArch:  x86_64 aarch64

Requires:       fuse-libs
Requires:       nss
Requires:       nss-tools
Requires:       libnetfilter_queue
Requires:       polkit
Requires:       python3

Suggests:       iptables
Suggests:       nftables
Suggests:       firewalld
Suggests:       ufw
Suggests:       sudo

%description
Steamcommunity 302 is a reverse proxy acceleration tool for Steam, GitHub,
and related services. Use the s302 command to start it.

%description -l zh_CN
羽翼城制作的 Steam、Github 等反代加速工具，使用 s302 命令启动。

%prep
%setup -c -T
cp -p %{SOURCE0} ./steamcommunity302.AppImage
chmod 0755 ./steamcommunity302.AppImage
./steamcommunity302.AppImage --appimage-extract

%build
# Upstream ships prebuilt AppImage and binaries.

%install
install -Dm755 ./steamcommunity302.AppImage %{buildroot}/opt/%{name}/steamcommunity302.AppImage

install -Dm755 squashfs-root/usr/bin/steamcommunity_302.cli %{buildroot}/usr/lib/%{name}/steamcommunity_302.cli
install -Dm755 squashfs-root/usr/bin/steamcommunity_302.caddy %{buildroot}/usr/lib/%{name}/steamcommunity_302.caddy
install -Dm755 squashfs-root/usr/bin/s302-service-installer %{buildroot}/usr/lib/%{name}/s302-service-installer
install -Dm755 squashfs-root/usr/bin/iframe_api %{buildroot}/usr/lib/%{name}/iframe_api
install -Dm644 squashfs-root/usr/bin/iframe_api.js %{buildroot}/usr/lib/%{name}/iframe_api.js
install -Dm644 squashfs-root/usr/bin/S302_rules.ini %{buildroot}/usr/lib/%{name}/S302_rules.ini
install -Dm644 squashfs-root/usr/bin/s302-service-manifest.json %{buildroot}/usr/lib/%{name}/s302-service-manifest.json

install -dm755 %{buildroot}%{_bindir}
ln -s /usr/lib/%{name}/steamcommunity_302.cli %{buildroot}%{_bindir}/steamcommunity302-cli
install -Dm755 %{SOURCE1} %{buildroot}%{_bindir}/s302

%files
%{_bindir}/s302
%{_bindir}/steamcommunity302-cli
/opt/%{name}/
/usr/lib/%{name}/

%changelog
* Wed Apr 22 2026 Hansel <hansel@example.com> - 14.0.02-1
- init package
