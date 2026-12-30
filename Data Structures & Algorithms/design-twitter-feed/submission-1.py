class Twitter:

    def __init__(self):
        self.tweets = {} # userid: [(time, tweetId)]
        self.following = {} # userid: {following}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId in self.tweets:
            self.tweets[userId].append((self.time, tweetId))
        else:
            self.tweets[userId] = [(self.time, tweetId)]
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        count = 0
        result = []
        heap = []
        for user, tweets in self.tweets.items():
            if user == userId or (userId in self.following and user in self.following[userId]):
                index = len(tweets)-1
                # time, tweetid, user, index in self.tweets[user]
                print(tweets[index])
                new = (tweets[index][0], tweets[index][1], user, index)
                heapq.heappush(heap, new)
        while heap and count < 10:
            tweet = heapq.heappop(heap)
            result.append(tweet[1])
            index = tweet[3]
            if index > 0:
                new = self.tweets[tweet[2]][index-1]
                heapq.heappush(heap, (new[0],new[1], tweet[2], index - 1))
            count += 1
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].add(followeeId)
        else:
            self.following[followerId] = {followeeId}

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)
