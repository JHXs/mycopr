%global debug_package %{nil}
%global package_version 0.8.0

Name:           systemctl-tui
Version:        %{package_version}
Release:        1%{?dist}
Summary:        A fast, simple TUI for interacting with systemd services and their logs

License:        MIT
URL:            https://github.com/rgwood/systemctl-tui
Source0:        %{URL}/releases/download/v%{version}/systemctl-tui-x86_64-unknown-linux-musl.tar.gz
Source1:        %{URL}/releases/download/v%{version}/systemctl-tui-aarch64-unknown-linux-musl.tar.gz
Source2:        %{URL}/raw/refs/tags/v%{version}/LICENSE
Source3:        %{URL}/raw/refs/tags/v%{version}/README.md

ExclusiveArch:  x86_64 aarch64

%description
systemctl-tui is an unofficial terminal user interface for systemctl, providing
an interactive way to inspect and manage systemd units.

%prep
%ifarch x86_64
%setup -q -c -T -a 0
%endif
%ifarch aarch64
%setup -q -c -T -a 1
%endif
cp -p %{SOURCE2} LICENSE
cp -p %{SOURCE3} README.md

%build
# no build steps needed

%install
install -Dm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

%changelog
* Wed Apr 22 2026 hansel <58466533+JHXs@users.noreply.github.com> - 0.5.2-1
- Initial package
