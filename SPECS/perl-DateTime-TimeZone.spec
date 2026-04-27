Name:           perl-DateTime-TimeZone
Version:        2.62
Release:        1%{?dist}
Summary:        Time zone objects and factory for Perl
Summary(ru):    Объекты часовых поясов и фабрика для Perl
License:        (GPL-1.0-or-later OR Artistic-1.0-Perl) AND LicenseRef-Fedora-Public-Domain
URL:            https://metacpan.org/pod/DateTime::TimeZone
Source0:        https://cpan.metacpan.org/authors/id/D/DR/DROLSKY/DateTime-TimeZone-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(Class::Singleton) >= 1.6
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Module::Runtime) >= 0.016
BuildRequires:  perl(Params::ValidationCompiler) >= 0.31
BuildRequires:  perl(Test::Fatal) >= 0.017
BuildRequires:  perl(Test::Requires) >= 0.11

Requires:       perl
Requires:       perl(Class::Singleton) >= 1.6
Requires:       perl(Module::Runtime) >= 0.016
Requires:       perl(Params::ValidationCompiler) >= 0.31

%description
DateTime::TimeZone provides time zone objects and a factory for looking up time
zones by name. It encapsulates time zone rules (including daylight saving
transitions) so applications can reliably convert times across zones.

This distribution is commonly used by DateTime-based applications, schedulers,
and any Perl code that needs correct time zone handling.

%description -l ru
DateTime::TimeZone предоставляет объекты часовых поясов и фабрику для поиска
часовых поясов по имени. Модуль инкапсулирует правила переходов (включая летнее/
зимнее время), чтобы приложения могли корректно конвертировать время между зонами.

Дистрибутив обычно используется в экосистеме DateTime, планировщиках и любых
Perl-приложениях, где важна правильная работа с часовыми поясами.

%prep
%autosetup -n DateTime-TimeZone-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%check
%make_build test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc Changes


%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 2.62-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
