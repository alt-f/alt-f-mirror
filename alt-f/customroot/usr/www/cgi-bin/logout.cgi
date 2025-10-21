#!/bin/sh

if test -n "$HTTP_COOKIE"; then
    ALTFID=$(echo $HTTP_COOKIE | sed -n 's/ALTFID=\([^[:space:],;]*\).*/\1/p')
    if test -n "$ALTFID"; then rm -f /tmp/sessions/$ALTFID; fi
fi
rm -f /tmp/firstboot

. common.sh
gotopage /cgi-bin/login.cgi

