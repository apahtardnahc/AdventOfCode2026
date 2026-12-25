import fs from 'node:fs';
import { format } from 'node:path';





const answer = [];
// read input first 

// sanatise data
const inputData = fs.readFileSync('day1input.txt', 'utf8');


const formatData = () => {
    // split data 
    // check if when parsed it's a number 
    const dataToArray = inputData.split('\n')
    const formattedData =
        dataToArray.map(x => {
            // first parse 

            const curr = parseInt(x)
            if (!isNaN(curr)) {
                return curr
            }
        }).filter(x => x !== null && x != undefined)

    return formattedData
}


const formattedData = formatData();
// it's reading 290 as 290 so we need to split when we read file
// place data into array 
// data formatted 

// go through all data and add to hash set 
// we're going for the largest values 

let dataMap = new Map();


formattedData.forEach(element => {
    if (dataMap.has(element)) {
        // { key: element , value : freq}
        let curr = dataMap.get(element);

        return dataMap.set(element, curr + 1)
    }

    dataMap.set(element, 1)
});

// Let's get one min remove it and then get the next min remove it and then the final min 

let min = {
    key: 0,
    value: 1000000000000000000000000
};

dataMap.forEach((value, key) => {
    // console.log(y, x)
    console.log("Current Max ", min, "Comparison ", { key, value })
    if (value < min.value) {
        min = { key, value }
    }
    console.log("Current Max ", min, "Comparison ", { key, value })
    return min
}
)

answer.push(min);



dataMap.delete(min.key);

min = {
    key: 0,
    value: 1000000000000000000
};

dataMap.forEach((value, key) => {
    // console.log(y, x)
    console.log("Current Max ", min, "Comparison ", { key, value })
    if (value < min.value) {
        min = { key, value }
    }
    console.log("Current Max ", min, "Comparison ", { key, value })
    return min
}
)

answer.push(min);

dataMap.delete(min.key);

min = {
    key: 0,
    value: 100000000000000000
};

dataMap.forEach((value, key) => {
    // console.log(y, x)
    console.log("Current Max ", min, "Comparison ", { key, value })
    if (value < min.value) {
        min = { key, value }
    }
    console.log("Current Max ", min, "Comparison ", { key, value })
    return min
}
)

answer.push(min);

console.log(answer)

let fin = 1;
answer.forEach(x => {
    console.log(fin * x.key);
    fin = fin * x.key;
})
console.log("Final answer pt1 ", fin)
