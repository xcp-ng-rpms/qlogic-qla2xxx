%global package_speccommit 5670d9557cca9b95f51b25a59e2a1f694873aa7e
%global usver 10.02.13.00_k
%global xsver 1
%global xsrel %{xsver}%{?xscount}%{?xshash}
%global package_srccommit 10.02.13.00_k
%define vendor_name Qlogic
%define vendor_label qlogic
%define driver_name qla2xxx

%if %undefined module_dir
%define module_dir updates
%endif

## kernel_version will be set during build because then kernel-devel
## package installs an RPM macro which sets it. This check keeps
## rpmlint happy.
%if %undefined kernel_version
%define kernel_version dummy
%endif

Summary: %{vendor_name} %{driver_name} device drivers
Name: %{vendor_label}-%{driver_name}
Version: 10.02.13.00_k
Release: %{?xsrel}.1.0.kernelpreview.1.0.testv0.1%{?dist}
License: GPL
Source0: qlogic-qla2xxx-10.02.13.00_k.tar.gz
Patch0: fix-livepatching.patch
# Origin: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b6df15aec8c3441357d4da0eaf4339eb20f5999f
# Note that this fix is already applied in qlogic-qla2xxx-alt
Patch1: 0001-scsi-qla2xxx-Validate-sp-before-freeing-associated-m.patch

BuildRequires: gcc
BuildRequires: kernel-devel >= 4.19.325-cip137.8.0.46.16
%{?_cov_buildrequires}
Provides: vendor-driver
Requires: %{name}-firmware
Requires: kernel-uname-r = %{kernel_version}
Requires(post): /usr/sbin/depmod
Requires(postun): /usr/sbin/depmod

%description
%{vendor_name} %{driver_name} device drivers for the Linux Kernel
version %{kernel_version}.

%prep
%autosetup -p1 -n %{name}-%{version}
%{?_cov_prepare}

%build
%{?_cov_wrap} %{make_build} -C /lib/modules/%{kernel_version}/build M=$(pwd) KVER=%{kernel_version} KSRC=/lib/modules/%{kernel_version}/build modules

%install
%{?_cov_wrap} %{__make} %{?_smp_mflags} -C /lib/modules/%{kernel_version}/build M=$(pwd) KVER=%{kernel_version} INSTALL_MOD_PATH=%{buildroot} INSTALL_MOD_DIR=%{module_dir} DEPMOD=/bin/true modules_install

# mark modules executable so that strip-to-file can strip them
find %{buildroot}/lib/modules/%{kernel_version} -name "*.ko" -type f | xargs chmod u+x

%{?_cov_install}

%post
/sbin/depmod %{kernel_version}
%{regenerate_initrd_post}

%postun
/sbin/depmod %{kernel_version}
%{regenerate_initrd_postun}

%posttrans
%{regenerate_initrd_posttrans}

%files
/lib/modules/%{kernel_version}/*/*.ko

%{?_cov_results_package}

%changelog

* Thu Dec 10 2026 Quentin Casasnovas <quentin.casasnovas@vates.tech> - 10.02.13.00_k-1.1.0.kernelpreview.1
- Sync with 10.02.13.00_k-1.1
- **Upstream Changelog**:
  * Wed Dec 02 2026 Yann Sionneau <yann.sionneau@vates.tech> - 10.02.13.00_k-1.1
  - Fix possible NULL pointer crash by backporting upstream b6df15aec8c3441357d4da0eaf4339eb20f5999f

* Mon Nov 16 2026 Quentin Casasnovas <quentin.casasnovas@vates.tech> - 10.02.13.00_k-1.0.kernelpreview.1
- Rebuild for kernel v4.19.325-cip137

* Thu Feb 20 2025 Stephen Cheng <stephen.cheng@cloud.com> - 10.02.13.00_k-1
- CP-53545: Upgrade qla2xxx driver to version 10.02.13.00_k

* Tue Aug 13 2024 Stephen Cheng <stephen.cheng@cloud.com> - 10.02.12.01_k-1
- CP-50623: Upgrade qla2xxx driver to version 10.02.12.01_k

* Mon Apr 01 2024 Stephen Cheng <stephen.cheng@citrix.com> - 10.02.11.00_k-1
- CP-47037: Upgrade qla2xxx driver to version 10.02.11.00_k

* Mon Aug 21 2023 Ross Lagerwall <ross.lagerwall@citrix.com> - 10.02.09.00_k-2
- CA-381740: Fix livepatching with the qla2xxx module

* Fri May 19 2023 Stephen Cheng <stephen.cheng@citrix.com> - 10.02.09.00_k-1
- CP-41026: Upgrade qla2xxx driver to version 10.02.09.00_k

* Thu Nov 17 2022 Zhuangxuan Fei <zhuangxuan.fei@citrix.com> - 10.02.08.01_k-1
- CP-41022: Upgrade qla2xxx driver to version 10.02.08.01_k

* Thu Sep 22 2022 Zhuangxuan Fei <zhuangxuan.fei@citrix.com> - 10.02.06.02_k-1
- CP-40166: Upgrade qla2xxx driver to version 10.02.06.02_k

* Mon Feb 14 2022 Ross Lagerwall <ross.lagerwall@citrix.com> - 10.01.00.54.80.0_k-3
- CP-38416: Enable static analysis

* Wed Dec 02 2020 Ross Lagerwall <ross.lagerwall@citrix.com> - 10.01.00.54.80.0_k-2
- CP-35517: Fix the build for koji

* Wed Oct 30 2019 Deli Zhang <deli.zhang@citrix.com> - 10.01.00.54.80.0_k-1
- CP-32369: (QL-705,QL-717) Updating qlogic-qla2xxx to 10.01.00.54.80.0-k

* Wed Sep 20 2017 Simon Rowe <simon.rowe@citrix.com> - 8.07.00.56.71-1
- UPD-136: (QL-646) Updating qlogic-qla2xxx to 8.07.00.56.71
