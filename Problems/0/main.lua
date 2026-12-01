
local numbers_to_check=525000

local sum=0

local odd_numbers_to_check=numbers_to_check//2


for i=0,odd_numbers_to_check-1 do
    local number=(i*2)+1
    local square_number=number*number
    sum=sum+square_number
end

print("Answer: "..sum)