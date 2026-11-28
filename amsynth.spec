Summary:	Virtual-analog polyphonic synthesizer for ALSA, OSS and JACK
Name:	amsynth
Version:	2.0.1
Release:	1
License:	GPL-2.0-or-later
Group:	Sound
Url:		https://amsynth.github.io/
Source0:	https://github.com/amsynth/amsynth/releases/download/release-%{version}/%{name}-%{version}.tar.gz
# The two patches below are needed: rediff them when updating
Patch0:	amsynth-2.0.0-use-ladish-instead-of-lash.patch
Patch1:	amsynth-2.0.0-fix-desktop-file.patch
BuildRequires:	autoconf-archive
BuildRequires:	automake
BuildRequires:	gettext
BuildRequires:	intltool
BuildRequires:	libtool-base
BuildRequires:	make
# pandoc is ExclusiveArch x86_64 znver1, so other arches ship without man pages
%ifarch x86_64 znver1
BuildRequires:	pandoc
%endif
BuildRequires:	slibtool
BuildRequires:	alsa-oss-devel
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(dssi)
BuildRequires:	pkgconfig(freetype2)
BuildRequires:	pkgconfig(gtk+-2.0) >= 2.20.0
BuildRequires:	pkgconfig(gtkmm-2.4) >= 2.6.0
BuildRequires:	pkgconfig(jack)
BuildRequires:	pkgconfig(liblash)
BuildRequires:	pkgconfig(liblo)
BuildRequires:	pkgconfig(libpng)
BuildRequires:	pkgconfig(lv2)
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(xcomposite)
BuildRequires:	pkgconfig(xcursor)
BuildRequires:	pkgconfig(xext)
BuildRequires:	pkgconfig(xinerama)
BuildRequires:	pkgconfig(xrandr)
BuildRequires:	pkgconfig(xrender)
BuildRequires:	pkgconfig(zlib)

%description
Amsynth is a standalone polyphonic subtractive synthesizer. It supports OSS,
ALSA and JACK for Audio and MIDI I/O.
Features are as follows:
o Dual oscillators with classic waveforms (sine, saw, square, noise).
o 12/24 dB/oct resonant filter (low-pass, high-pass, band-pass, notch).
o Independent ADSR envelopes for filter & amplitude.
o LFO which can module the oscillators, filter, and amplitude.
o Distortion effect.
o Reverb.
o Lot of presets.

%files -f %{name}.lang
%license COPYING
%doc AUTHORS CHANGELOG.md README.md
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/appdata/%{name}.appdata.xml
%{_datadir}/appdata/*.metainfo.xml
%{_iconsdir}/hicolor/*/apps/%{name}.png
%{_iconsdir}/hicolor/scalable/apps/%{name}.svg
%ifarch x86_64 znver1
%{_mandir}/man1/%{name}.1*
%{_mandir}/de/man1/%{name}.1*
%{_mandir}/fr/man1/%{name}.1*
%endif

#-----------------------------------------------------------------------------

%package dssi
Summary:	Amsynth DSSI synthesizer plugin
Group:		Sound
Requires:	%{name} = %{EVRD}

%description dssi
This is the DSSI synthesizer plugin of amsynth, which can be used with DSSI
hosts like qtractor, ghostess, rosegarden and others.

%files dssi
%{_libdir}/dssi/%{name}_dssi.so
%{_libdir}/dssi/%{name}_dssi/%{name}_dssi_ui

#-----------------------------------------------------------------------------

%package plugin-lv2
Summary:	Amsynth LV2 synthesizer plugin
Group:		Sound
Requires:	%{name} = %{EVRD}

%description plugin-lv2
This is the LV2 synthesizer plugin of amsynth, which can be used with LV2
hosts like qtractor, ardour, zynjacku and others.

%files plugin-lv2
%{_libdir}/lv2/%{name}.lv2/*

#-----------------------------------------------------------------------------

%package plugin-vst
Summary:	Amsynth VST synthesizer plugin
Group:		Sound
Requires:	%{name} = %{EVRD}

%description plugin-vst
This is the VST synthesizer plugin of amsynth, which can be used with VST
hosts.

%files plugin-vst
%{_libdir}/vst/%{name}_vst.so

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n %{name}-%{version}

# Fix FSF address
sed -i 's/51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA/31 Milk Street, # 960789, Boston, MA 02196, USA/g' COPYING


%build
autoreconf -vfi
export LDFLAGS="%{ldflags} -lX11"
%configure	--disable-static \
	--with-alsa \
	--with-gui \
	--with-jack \
	--with-lash \
	--with-lv2 \
	--with-oss \
	--with-nsm \
%ifarch x86_64 znver1
	--with-pandoc
%else
	--without-pandoc
%endif

%make_build


%install
%make_install

%find_lang %{name}
