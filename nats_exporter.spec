%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: nats_exporter
Version: 0.20.3
Release: 2%{?dist}
Summary: Prometheus exporter for NATS metrics
License: ASL 2.0
URL:     https://github.com/nats-io/prometheus-nats-exporter

Source0: https://github.com/nats-io/prometheus-nats-exporter/releases/download/v%{version}/prometheus-nats-exporter-v%{version}-linux-x86_64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for NATS.

%prep
%setup -q -D -c prometheus-nats-exporter-v%{version}-linux-x86_64
mv -v prometheus-nats-exporter %{name}

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.20.3-2
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.20.3-1
- Update to 0.20.3
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Dependency updates #458
- Build with Go 1.27.2 #457 #447
- Bump alpine to 3.24.2 in container image #451
- CI action updates #440 #448 #449 #450 #453 #454 #455 #456
* Sat Sep 05 2026 Ivan Garcia <igarcia@cloudox.org> - 0.20.2-1
- Initial packaging for the 0.20.2 branch
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 0.20.1-1
- Initial packaging for the 0.20.1 branch
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 0.19.2-1
- Initial packaging for the 0.19.2 branch
