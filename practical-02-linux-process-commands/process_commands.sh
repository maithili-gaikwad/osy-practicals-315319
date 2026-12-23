ps -o pid,ppid,ni,stat,comm -p $$
sleep 5 &
BG_PID=$!
echo "Started background sleep process PID=$BG_PID"
ps -o pid,ppid,ni,stat,comm -p $BG_PID
nice -n 10 sleep 8 &
NICE_PID=$!
echo "Started nice process PID=$NICE_PID with niceness +10"
renice -n 15 -p $NICE_PID
kill -15 $NICE_PID
wait $BG_PID
echo "Background process $BG_PID completed cleanly"
top -b -n 1 | head -n 12
