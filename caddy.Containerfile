ARG BASE=docker.io/library/caddy:2.11.9-alpine

FROM $BASE
RUN <<EOF
printf "%s" '
{
    admin   off
}

{$DOMAIN} {
    reverse_proxy /static/*           {$STATIC_FILES}
    reverse_proxy /soundboard/files/* {$STATIC_FILES}
    reverse_proxy /@apm-rum/*         {$STATIC_FILES}
    reverse_proxy                     {$AN_WEBSITE}
}
' > /etc/caddy/Caddyfile
EOF
