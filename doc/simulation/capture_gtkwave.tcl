# Capture one GTKWave report figure using settings supplied by the launcher.

proc env_list {name} {
    if {![info exists ::env($name)] || $::env($name) eq ""} {
        return [list]
    }
    return [split $::env($name) "|"]
}

set signals [env_list GTKWAVE_SIGNALS]
set decimal_signals [env_list GTKWAVE_DECIMAL_SIGNALS]
set binary_signals [env_list GTKWAVE_BINARY_SIGNALS]

set added [gtkwave::addSignalsFromList $signals]
if {$added != [llength $signals]} {
    puts stderr "Expected [llength $signals] signals, added $added"
    gtkwave::/File/Quit
    exit 2
}

gtkwave::/Edit/Set_Trace_Max_Hier 1
gtkwave::setLeftJustifySigs 1

if {[llength $decimal_signals] > 0} {
    gtkwave::highlightSignalsFromList $decimal_signals
    gtkwave::/Edit/Data_Format/Decimal
    gtkwave::/Edit/UnHighlight_All
}

if {[llength $binary_signals] > 0} {
    gtkwave::highlightSignalsFromList $binary_signals
    gtkwave::/Edit/Data_Format/Binary
    gtkwave::/Edit/UnHighlight_All
}

gtkwave::setZoomRangeTimes $::env(GTKWAVE_START) $::env(GTKWAVE_END)
gtkwave::setTraceScrollbarRowValue 0

if {[info exists ::env(GTKWAVE_MARKERS)] && $::env(GTKWAVE_MARKERS) ne ""} {
    set marker_index 0
    foreach marker_spec [split $::env(GTKWAVE_MARKERS) "|"] {
        set parts [split $marker_spec ":"]
        set marker_time [lindex $parts 0]
        set marker_label [join [lrange $parts 1 end] ":"]
        if {$marker_index == 0} {
            gtkwave::setMarker $marker_time
        }
        if {$marker_index < 26} {
            set marker_name [format %c [expr {65 + $marker_index}]]
            gtkwave::setNamedMarker $marker_name $marker_time $marker_label
        }
        incr marker_index
    }
}

gtkwave::presentWindow
update idletasks
# Allow WSLg to map and paint the window before reading its pixels.
after 2500 {set ::capture_ready 1}
vwait ::capture_ready
update
gtkwave::/File/Grab_To_File $::env(GTKWAVE_OUTPUT)
gtkwave::/File/Quit
