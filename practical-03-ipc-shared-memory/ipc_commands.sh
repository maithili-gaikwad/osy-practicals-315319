who -T
mesg
mesg y
echo "Scheduled lab maintenance in 10 minutes" > /tmp/lab_notice.txt
cat /tmp/lab_notice.txt
ipcs -m
ipcs -m -p
ipcs -q
rm -f /tmp/lab_notice.txt
