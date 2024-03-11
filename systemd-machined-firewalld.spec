#
# spec file for package systemd-machined-firewalld
#
# Copyright (c) 2024 SUSE LLC
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#


Name:           systemd-machined-firewalld
Version:        1
Release:        0
Summary:        Firewalld zone definitions
License:        MIT
Url:            https://github.com/systemd/systemd/pull/15412
Source:         container-ve.xml
Source:         container-vz.xml
Requires:       systemd-container
Requires:       systemd-network
Requires:       firewalld
Supplements:    (firewalld and systemd-container)

%description
Automatically add all machined generated network interfaces into a
separate zone

%prep
%setup -qcT

%install
install -D -m644 %{SOURCE0} %{buildroot}/usr/lib/firewalld/zones/container-ve.xml
install -D -m644 %{SOURCE1} %{buildroot}/usr/lib/firewalld/zones/container-vz.xml

%files
%dir /usr/lib/firewalld
%dir /usr/lib/firewalld/zones
/usr/lib/firewalld/zones/container-ve.xml
/usr/lib/firewalld/zones/container-vz.xml

%changelog

